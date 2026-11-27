#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/bench95_ownership_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/final91_ownership_v2.py (sha256 c42abf3f51bec64fb70a18e3df4d016c8bd602d8fcacba1fac14cd04e4309a74) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/final56_ownership_v2.py (sha256 ad99c948a5aeef42) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Frozen baseline ownership + transformation engine for the final-309 RQ1
mutually exclusive category ablation.

VERSION 2.  Identical to v1 except that Option B is applied to the characters
categories 01-05 DESTROY, not only to the characters they OWN.  A whole-line
header deletion removes post-colon whitespace that sits outside the header's
ownership span (`def f(): body`, `elif x:      # c`, `while x: ` ); under v1
category 11 still claimed those characters, so 13 of 616 variants (56-task build) destroyed
another category's owned text.  v2 subtracts each of categories 01-05's
destroyed set from category 11's candidate gaps and exposes `destroyed_spans`
per category so the audit can check isolation exactly rather than by substring
match.  Ownership for categories 01-10 is unchanged.

Methodology is recovered verbatim from the validated 351-task implementation in
old_dataset_198/scripts/28*.py.  Provenance, per category:

    01 import_statements              28e_create_no_import_statements_dataset.py
                                        remove_import_statements / import_nodes /
                                        find_structural_pass_lines
    02 global_declarations            28k_create_no_global_declarations_dataset.py
                                        remove_global_declarations
    03 function_class_signatures      28p_create_no_function_class_signatures_dataset.py
                                        remove_function_class_signatures / find_header_colon
    04 conditional_headers            28s_audit_conditional_removal_compatibility.py
                                        build_header_spans_and_actions / find_else_colon
    05 loop_headers                   28w_audit_loop_removal_compatibility.py
                                        build_header_spans_and_actions / find_loop_else_colon
    06 io_statements                  28ap_audit_mutually_exclusive_io_spans.py
                                        io_call_owner / maximal collapse
    07 return_control_transfer        28as_audit_mutually_exclusive_return_control_spans.py
                                        control_kind / build_deletion_spans
    08 assignment_expression_ops      28av_audit_mutually_exclusive_assignment_expression_spans.py
                                        classify_operation_owner / unit_kind
    09 comments                       28ay_audit_mutually_exclusive_comment_spans.py
                                        physical_line_span
    10 blank_lines                    28bb_audit_mutually_exclusive_blank_line_spans.py
                                        is_original_blank_line
    11 whitespace_formatting          28be_audit_mutually_exclusive_whitespace_formatting_spans.py
                                        minimal_preserved_whitespace / deletion_spans_for_gap /
                                        protected_token_spans / token_signature

APPROVED DEVIATION -- "Option B" (approved 2026-08-12).  The historical
implementation never audited pairwise span disjointness; 28bh's cross_category
scope checks only prompt paths and counts.  Option B keeps every category
definition, detector and deletion mechanism unchanged and completes the
precedence already written in 28av.classify_operation_owner so that all 55
category pairs are character-disjoint.  Every carve-out taken under Option B is
recorded in `option_b_carveouts` with the losing category, the winning category
and the reason, so the deviation is auditable rather than silent.

Resolution order (highest priority first):

    09 comments            comment tokens are protected from every other category
    10 blank_lines         baseline blank lines are protected from every other category
    03 / 04 / 05           structural headers beat 06/07/08          (historical: io_call_owner)
    06 io_statements       beats 02/07/08                            (historical: 28av)
    01 / 02                statement-level line categories
    07 return_control_transfer
    08 assignment_expression_operations   (residual)
    11 whitespace_formatting              (loses to everything)

All offsets are character offsets into the ORIGINAL visible code.  Parsing is
performed on a mask-substituted copy; offsets are always resolved against the
original, exactly as node_offsets(node, visible_code) does historically.

This module performs static AST/token analysis only.  It never executes a
benchmark program, a test, an evaluator or a model.
"""

from __future__ import annotations

import ast
import io
import re
import tokenize
from collections import defaultdict

MASK = "[MASK]"

CATEGORIES = [
    (1, "import_statements", "01_no_import_statements"),
    (2, "global_declarations", "02_no_global_declarations"),
    (3, "function_class_signatures", "03_no_function_class_signatures"),
    (4, "conditional_headers", "04_no_conditional_headers"),
    (5, "loop_headers", "05_no_loop_headers"),
    (6, "io_statements", "06_no_io_statements"),
    (7, "return_control_transfer", "07_no_return_control_transfer"),
    (8, "assignment_expression_operations", "08_no_assignment_expression_operations"),
    (9, "comments", "09_no_comments"),
    (10, "blank_lines", "10_no_blank_lines"),
    (11, "whitespace_formatting", "11_no_whitespace_formatting"),
]

CATEGORY_NAME = {number: name for number, name, _ in CATEGORIES}
VARIANT_NAME = {number: variant for number, _, variant in CATEGORIES}

# 28ap_audit_mutually_exclusive_io_spans.py :: IO_NAMES
IO_NAMES = {"input", "print", "open", "read", "readline", "readlines", "write"}

# 28av :: OPERATION_TYPES
OPERATION_TYPES = (ast.BinOp, ast.BoolOp, ast.UnaryOp, ast.Compare, ast.NamedExpr)

# 28av :: ASSIGNMENT_TYPES / 28k :: GLOBAL_TYPES
ASSIGNMENT_TYPES = (ast.Assign, ast.AnnAssign, ast.AugAssign)

# 28p :: DEFINITION_TYPES
DEFINITION_TYPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)

# 28be :: LAYOUT_TOKEN_TYPES
LAYOUT_TOKEN_TYPES = {
    tokenize.NEWLINE,
    tokenize.NL,
    tokenize.INDENT,
    tokenize.DEDENT,
    tokenize.ENDMARKER,
}

HORIZONTAL_WHITESPACE = re.compile(r"[ \t\f]+")


class OwnershipError(ValueError):
    """Raised when the source violates an invariant the historical code asserted."""


# --------------------------------------------------------------------------
# offsets and mask substitution
# --------------------------------------------------------------------------

def line_start_offsets(code):
    offsets = []
    current = 0
    for line in code.splitlines(keepends=True):
        offsets.append(current)
        current += len(line)
    if not offsets:
        offsets.append(0)
    return offsets


def byte_to_character_column(line, byte_column):
    """28ap :: byte_to_character_column -- ast columns are utf-8 byte offsets."""
    return len(line.encode("utf-8")[:byte_column].decode("utf-8", errors="ignore"))


def split_line_content_and_ending(line):
    """28bb :: split_line_content_and_ending"""
    if line.endswith("\r\n"):
        return line[:-2], "\r\n"
    if line.endswith("\n"):
        return line[:-1], "\n"
    if line.endswith("\r"):
        return line[:-1], "\r"
    return line, ""


def is_original_blank_line(line):
    """28bb :: is_original_blank_line"""
    content, _ = split_line_content_and_ending(line)
    return content == "" or content.isspace()


def _mask_line_index(code):
    lines = code.splitlines(keepends=True)
    hits = [i for i, line in enumerate(lines)
            if split_line_content_and_ending(line)[0].strip() == MASK]
    if len(hits) != 1:
        raise OwnershipError(f"expected exactly one standalone {MASK}, found {len(hits)}")
    return hits[0], lines


def replace_mask_with_pass(code):
    """28e/28ap/28as/28ay :: replace_mask_with_pass"""
    index, lines = _mask_line_index(code)
    content, ending = split_line_content_and_ending(lines[index])
    indent = content[: len(content) - len(content.lstrip())]
    lines[index] = indent + "pass" + ending
    return "".join(lines)


def replace_mask_with_equal_length_name(code):
    """28be :: replace_mask_with_equal_length_name -- 'MASKED' keeps every column aligned."""
    index, lines = _mask_line_index(code)
    content, ending = split_line_content_and_ending(lines[index])
    indent = content[: len(content) - len(content.lstrip())]
    suffix = content[len(indent) + len(MASK):]
    lines[index] = indent + "MASKED" + suffix + ending
    return "".join(lines)


def attach_parents(tree):
    """28ap :: attach_parents"""
    for parent in ast.walk(tree):
        for field, value in ast.iter_fields(parent):
            children = value if isinstance(value, list) else [value]
            for child in children:
                if isinstance(child, ast.AST):
                    child._mx_parent = parent
                    child._mx_parent_field = field
    tree._mx_parent = None
    tree._mx_parent_field = None


def ancestors(node):
    """28ap :: ancestors"""
    current = getattr(node, "_mx_parent", None)
    while current is not None:
        yield current
        current = getattr(current, "_mx_parent", None)


def direct_field_under(descendant, ancestor):
    """28ap :: direct_field_under"""
    current = descendant
    while current is not None:
        parent = getattr(current, "_mx_parent", None)
        if parent is ancestor:
            return getattr(current, "_mx_parent_field", None)
        current = parent
    return None


def call_name(node):
    """28ap :: call_name"""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return ""


class Offsets:
    """Maps (line, column) in the parsed copy to character offsets in the original."""

    def __init__(self, original):
        self.code = original
        self.lines = original.splitlines()
        self.keep = original.splitlines(keepends=True)
        self.starts = line_start_offsets(original)

    def absolute(self, line_number, character_column):
        return self.starts[line_number - 1] + character_column

    def node(self, node):
        start_column = byte_to_character_column(self.lines[node.lineno - 1], node.col_offset)
        end_column = byte_to_character_column(self.lines[node.end_lineno - 1], node.end_col_offset)
        return (self.absolute(node.lineno, start_column),
                self.absolute(node.end_lineno, end_column))

    def token(self, token):
        return (self.absolute(token.start[0], token.start[1]),
                self.absolute(token.end[0], token.end[1]))

    def physical_line(self, line_number):
        """28ay :: physical_line_span -- whole line including its terminator."""
        start = self.starts[line_number - 1]
        end = self.starts[line_number] if line_number < len(self.starts) else len(self.code)
        return start, end


# --------------------------------------------------------------------------
# span algebra
# --------------------------------------------------------------------------

def normalise(spans):
    """Merge into sorted, disjoint, half-open spans; drop empties."""
    cleaned = sorted((s, e) for s, e in spans if e > s)
    merged = []
    for start, end in cleaned:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def subtract(spans, removals):
    """spans minus removals, both normalised."""
    removals = normalise(removals)
    result = []
    for start, end in normalise(spans):
        cursor = start
        for r_start, r_end in removals:
            if r_end <= cursor or r_start >= end:
                continue
            if r_start > cursor:
                result.append((cursor, min(r_start, end)))
            cursor = max(cursor, r_end)
            if cursor >= end:
                break
        if cursor < end:
            result.append((cursor, end))
    return normalise(result)


def intersect(left, right):
    result = []
    for l_start, l_end in normalise(left):
        for r_start, r_end in normalise(right):
            start, end = max(l_start, r_start), min(l_end, r_end)
            if end > start:
                result.append((start, end))
    return normalise(result)


def total(spans):
    return sum(end - start for start, end in spans)


def non_whitespace_runs(code, start, end, protected):
    """28as :: build_deletion_spans -- non-whitespace characters only, minus protected."""
    protected = normalise([(max(p_start, start), min(p_end, end))
                           for p_start, p_end in protected
                           if p_end > start and p_start < end])
    runs = []
    run_start = None
    for index in range(start, end):
        blocked = any(p_start <= index < p_end for p_start, p_end in protected)
        if not blocked and not code[index].isspace():
            if run_start is None:
                run_start = index
        elif run_start is not None:
            runs.append((run_start, index))
            run_start = None
    if run_start is not None:
        runs.append((run_start, end))
    return runs


def apply_edits(code, edits):
    """Edits are (start, end, replacement); applied right to left."""
    result = code
    for start, end, replacement in sorted(edits, key=lambda e: e[0], reverse=True):
        result = result[:start] + replacement + result[end:]
    return result


# --------------------------------------------------------------------------
# token signature (category 11 safety net)
# --------------------------------------------------------------------------

def token_signature(code):
    """28be :: token_signature -- lexical content ignoring layout and position."""
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(code).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None
    return [(token.type, token.string) for token in tokens
            if token.type not in LAYOUT_TOKEN_TYPES]


def local_lexical_signature(text):
    """28be :: local_lexical_signature"""
    return token_signature(text)


def same_pair_signature(left_token, right_token, whitespace):
    """28be :: same_pair_signature"""
    expected = [(left_token.type, left_token.string), (right_token.type, right_token.string)]
    return local_lexical_signature(left_token.string + whitespace + right_token.string) == expected


def minimal_preserved_whitespace(gap, left_token, right_token):
    """28be :: minimal_preserved_whitespace"""
    if same_pair_signature(left_token, right_token, ""):
        return "", None
    tested = set()
    for index, character in enumerate(gap):
        if character in tested:
            continue
        tested.add(character)
        if same_pair_signature(left_token, right_token, character):
            return character, index
    return gap, "all"


def deletion_spans_for_gap(start, end, gap, preserved, preserved_index):
    """28be :: deletion_spans_for_gap"""
    if preserved == gap:
        return []
    if preserved == "":
        return [(start, end)]
    if isinstance(preserved_index, int) and len(preserved) == 1:
        spans = []
        keep = start + preserved_index
        if start < keep:
            spans.append((start, keep))
        if keep + 1 < end:
            spans.append((keep + 1, end))
        return spans
    return []


# --------------------------------------------------------------------------
# shared analysis
# --------------------------------------------------------------------------

class Analysis:
    def __init__(self, visible_code):
        self.code = visible_code
        if visible_code.count(MASK) != 1:
            raise OwnershipError(f"visible code must contain exactly one {MASK}")

        self.parsing = replace_mask_with_pass(visible_code)
        self.tokenising = replace_mask_with_equal_length_name(visible_code)

        self.tree = ast.parse(self.parsing)
        attach_parents(self.tree)

        self.off = Offsets(visible_code)
        self.lines = visible_code.splitlines(keepends=True)
        self.parsing_lines = self.parsing.splitlines()

        self.tokens = list(tokenize.generate_tokens(io.StringIO(self.parsing).readline))
        self.ws_tokens = list(tokenize.generate_tokens(io.StringIO(self.tokenising).readline))

        self.mask_line = next(index + 1 for index, line in enumerate(self.lines)
                              if split_line_content_and_ending(line)[0].strip() == MASK)
        mask_column = self.lines[self.mask_line - 1].index(MASK)
        mask_start = self.off.starts[self.mask_line - 1] + mask_column
        self.mask_span = (mask_start, mask_start + len(MASK))

        self.blank_lines = [index + 1 for index, line in enumerate(self.lines)
                            if is_original_blank_line(line)]

        self.comment_tokens = [t for t in self.tokens if t.type == tokenize.COMMENT]
        self.comments_by_line = defaultdict(list)
        for token in self.comment_tokens:
            self.comments_by_line[token.start[0]].append(token)

        self.io_calls = self._io_calls()
        self.eligible_io, self.maximal_io, self.excluded_io = self._classify_io()

    # -- category 09 support -------------------------------------------------
    def comment_records(self):
        records = []
        for token in self.comment_tokens:
            line_number = token.start[0]
            parsing_content, _ = split_line_content_and_ending(self.parsing_lines[line_number - 1] + "\n")
            prefix = parsing_content[: token.start[1]]
            full_line = prefix.strip() == ""
            if full_line:
                span = self.off.physical_line(line_number)
            else:
                span = self.off.token(token)
            records.append({
                "span": span,
                "style": "full_line" if full_line else "inline",
                "line": line_number,
                "text": token.string,
            })
        return records

    def comment_spans(self):
        return normalise([record["span"] for record in self.comment_records()])

    # -- category 10 support -------------------------------------------------
    def blank_line_spans(self):
        """One span per baseline blank line.

        Deliberately NOT normalised: consecutive blank lines are adjacent spans
        and merging them would collapse distinct physical lines into a single
        ownership record, which §14 requires to stay per-construct.
        """
        return [self.off.physical_line(n) for n in self.blank_lines]

    # -- category 06 support -------------------------------------------------
    def _io_calls(self):
        return [node for node in ast.walk(self.tree)
                if isinstance(node, ast.Call) and call_name(node.func) in IO_NAMES]

    def io_call_owner(self, call):
        """28ap :: io_call_owner -- structural headers 03/04/05 outrank I/O."""
        for ancestor in ancestors(call):
            if isinstance(ancestor, (ast.FunctionDef, ast.AsyncFunctionDef)):
                field = direct_field_under(call, ancestor)
                if field in {"args", "returns"}:
                    return "function_class_signatures"
            if isinstance(ancestor, ast.ClassDef):
                field = direct_field_under(call, ancestor)
                if field in {"bases", "keywords"}:
                    return "function_class_signatures"
            if isinstance(ancestor, ast.If):
                if direct_field_under(call, ancestor) == "test":
                    return "conditional_headers"
            if isinstance(ancestor, ast.While):
                if direct_field_under(call, ancestor) == "test":
                    return "loop_headers"
            if isinstance(ancestor, (ast.For, ast.AsyncFor)):
                if direct_field_under(call, ancestor) in {"target", "iter"}:
                    return "loop_headers"
        return "io_statements"

    def _classify_io(self):
        eligible, excluded = [], []
        for call in self.io_calls:
            owner = self.io_call_owner(call)
            (eligible if owner == "io_statements" else excluded).append((call, owner))

        eligible_calls = [call for call, _ in eligible]
        eligible_ids = {id(call) for call in eligible_calls}
        maximal = []
        for call in eligible_calls:
            enclosing = None
            for ancestor in ancestors(call):
                if isinstance(ancestor, ast.Call) and id(ancestor) in eligible_ids:
                    enclosing = ancestor
                    break
            if enclosing is None:
                maximal.append(call)
        maximal.sort(key=lambda n: (n.lineno, n.col_offset, n.end_lineno, n.end_col_offset))
        return eligible_calls, maximal, excluded

    def maximal_io_spans(self):
        return [self.off.node(call) for call in self.maximal_io]

    # -- structural header spans (03/04/05) ----------------------------------
    def find_header_colon(self, node, from_position):
        """28p/28s/28w :: find_header_colon -- first depth-zero ':' after the header opens."""
        depth = 0
        for token in self.tokens:
            if token.start < from_position:
                continue
            if token.type == tokenize.OP:
                if token.string in "([{":
                    depth += 1
                elif token.string in ")]}":
                    depth -= 1
                elif token.string == ":" and depth == 0:
                    return token
            if token.type in {tokenize.NEWLINE} and depth == 0:
                break
        raise OwnershipError(f"no header colon found from {from_position}")

    def find_clause_colon(self, keyword, line_hint, column_hint, body):
        """Locate the ':' of an else/elif-style clause introduced by `keyword`."""
        target = None
        for token in self.tokens:
            if (token.type == tokenize.NAME and token.string == keyword
                    and token.start[0] >= line_hint and token.start[1] == column_hint):
                if body and token.start[0] >= body[0].lineno:
                    continue
                target = token
        if target is None:
            return None
        return target, self.find_header_colon(None, target.start)


# --------------------------------------------------------------------------
# per-category natural ownership
# --------------------------------------------------------------------------

def _import_records(analysis):
    """28e :: import_nodes + find_structural_pass_lines + remove_import_statements"""
    nodes = sorted(
        [n for n in ast.walk(analysis.tree) if isinstance(n, (ast.Import, ast.ImportFrom))],
        key=lambda n: (n.lineno, n.col_offset))

    for node in nodes:
        if node.end_lineno != node.lineno:
            raise OwnershipError(f"multiline import at line {node.lineno}")

    by_line = defaultdict(list)
    for node in nodes:
        by_line[node.lineno].append(node)
    for line_number, line_nodes in by_line.items():
        if len(line_nodes) != 1:
            raise OwnershipError(f"multiple imports on line {line_number}")

    structural_pass_lines = set()
    for parent in ast.walk(analysis.tree):
        if isinstance(parent, ast.Module):
            continue
        for _, value in ast.iter_fields(parent):
            if not isinstance(value, list) or not value:
                continue
            if not all(isinstance(item, ast.stmt) for item in value):
                continue
            if all(isinstance(item, (ast.Import, ast.ImportFrom)) for item in value):
                first = min(value, key=lambda item: (item.lineno, item.col_offset))
                structural_pass_lines.add(first.lineno)

    records = []
    for line_number, line_nodes in sorted(by_line.items()):
        node = line_nodes[0]
        line = analysis.lines[line_number - 1]
        content, ending = split_line_content_and_ending(line)
        line_start = analysis.off.starts[line_number - 1]
        node_start, node_end = analysis.off.node(node)

        prefix = content[: node_start - line_start]
        if prefix.strip():
            raise OwnershipError(f"code before import on line {line_number}")

        cursor = node_end - line_start
        while cursor < len(content) and (content[cursor].isspace() or content[cursor] == ";"):
            cursor += 1
        residual = content[cursor:].rstrip()
        if residual and not residual.startswith("#"):
            raise OwnershipError(f"code after import on line {line_number}: {content!r}")

        comment_span = None
        if residual.startswith("#"):
            comment_span = (line_start + cursor, line_start + cursor + len(residual))

        records.append({
            "node": node,
            "line": line_number,
            "line_span": analysis.off.physical_line(line_number),
            "content_span": (line_start, line_start + len(content)),
            "node_span": (node_start, node_end),
            "indent_span": (line_start, node_start),
            "comment_span": comment_span,
            "structural_pass": line_number in structural_pass_lines,
            "indent": prefix,
            "comment_text": residual if comment_span else "",
            "ending": ending,
            "source": ast.get_source_segment(analysis.parsing, node) or "",
        })
    return records


def _global_records(analysis):
    """28k :: remove_global_declarations -- module-level Assign/AnnAssign/AugAssign only."""
    nodes = [n for n in analysis.tree.body if isinstance(n, ASSIGNMENT_TYPES)]
    single, multi = defaultdict(list), []
    for node in nodes:
        if node.end_lineno > node.lineno:
            multi.append(node)
        else:
            single[node.lineno].append(node)

    records = []
    for node in multi:
        start, _ = analysis.off.physical_line(node.lineno)
        _, end = analysis.off.physical_line(node.end_lineno)
        records.append({
            "kind": "multiline",
            "nodes": [node],
            "line": node.lineno,
            "end_line": node.end_lineno,
            "span": (start, end),
            "source": ast.get_source_segment(analysis.parsing, node) or "",
        })

    for line_number, line_nodes in sorted(single.items()):
        overlapping = [s for s in analysis.tree.body
                       if s.lineno <= line_number <= s.end_lineno]
        if any(not isinstance(s, ASSIGNMENT_TYPES) for s in overlapping):
            raise OwnershipError(f"global shares line {line_number} with non-global code")
        line_start, line_end = analysis.off.physical_line(line_number)
        content, _ = split_line_content_and_ending(analysis.lines[line_number - 1])
        comments = analysis.comments_by_line.get(line_number, [])
        if len(comments) > 1:
            raise OwnershipError(f"multiple comments on global line {line_number}")
        comment_span = analysis.off.token(comments[0]) if comments else None
        records.append({
            "kind": "single",
            "nodes": sorted(line_nodes, key=lambda n: n.col_offset),
            "line": line_number,
            "end_line": line_number,
            "span": (line_start, line_end),
            "content_span": (line_start, line_start + len(content)),
            "comment_span": comment_span,
            "comment_text": comments[0].string if comments else "",
            "ending": analysis.lines[line_number - 1][len(content):],
            "source": " ; ".join(ast.get_source_segment(analysis.parsing, n) or ""
                                 for n in line_nodes),
        })
    return records


def _header_records(analysis, kind):
    """28p / 28s / 28w :: header span = statement start -> end of the header colon."""
    records = []

    if kind == "definition":
        for node in ast.walk(analysis.tree):
            if not isinstance(node, DEFINITION_TYPES):
                continue
            colon = analysis.find_header_colon(node, (node.lineno, node.col_offset))
            records.append(_header_record(analysis, node.lineno, node.col_offset, colon,
                                          node.body, type(node).__name__))

    elif kind == "conditional":
        for node in ast.walk(analysis.tree):
            if not isinstance(node, ast.If):
                continue
            colon = analysis.find_header_colon(node, (node.lineno, node.col_offset))
            keyword = _source_keyword(analysis, node)
            records.append(_header_record(analysis, node.lineno, node.col_offset, colon,
                                          node.body, keyword))
            clause = _else_clause(analysis, node)
            if clause is not None:
                token, colon = clause
                records.append(_header_record(analysis, token.start[0], node.col_offset,
                                              colon, node.orelse, "else"))

    elif kind == "loop":
        for node in ast.walk(analysis.tree):
            if not isinstance(node, (ast.For, ast.AsyncFor, ast.While)):
                continue
            colon = analysis.find_header_colon(node, (node.lineno, node.col_offset))
            records.append(_header_record(analysis, node.lineno, node.col_offset, colon,
                                          node.body, type(node).__name__))
            clause = _else_clause(analysis, node)
            if clause is not None:
                token, colon = clause
                records.append(_header_record(analysis, token.start[0], node.col_offset,
                                              colon, node.orelse, "loop_else"))

    records.sort(key=lambda r: r["span"][0])
    for left, right in zip(records, records[1:]):
        if left["end_line"] >= right["start_line"]:
            raise OwnershipError(
                f"overlapping {kind} headers at lines {left['start_line']}/{right['start_line']}")
    return records


def _source_keyword(analysis, node):
    """28s :: source_keyword -- distinguish `if` from `elif` by reading the source."""
    line = analysis.parsing_lines[node.lineno - 1]
    return "elif" if line[node.col_offset:].startswith("elif") else "if"


def _else_clause(analysis, node):
    """Locate an `else:` belonging to `node` (28s find_else_colon / 28w find_loop_else_colon)."""
    if not node.orelse:
        return None
    # An `elif` chain is represented as a single If in orelse starting on its own line.
    if (len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If)
            and isinstance(node, ast.If)
            and _source_keyword(analysis, node.orelse[0]) == "elif"):
        return None
    body_end = max(s.end_lineno for s in node.body)
    first_orelse = min(s.lineno for s in node.orelse)
    for token in analysis.tokens:
        if (token.type == tokenize.NAME and token.string == "else"
                and body_end < token.start[0] <= first_orelse
                and token.start[1] == node.col_offset):
            return token, analysis.find_header_colon(None, token.start)
    raise OwnershipError(f"else clause of statement at line {node.lineno} not located")


def _header_record(analysis, start_line, start_column, colon, body, kind):
    start = analysis.off.absolute(start_line, start_column)
    end = analysis.off.absolute(colon.end[0], colon.end[1])
    end_line = colon.end[0]
    line_start, line_end = analysis.off.physical_line(start_line)
    _, last_line_end = analysis.off.physical_line(end_line)
    final_content, ending = split_line_content_and_ending(analysis.lines[end_line - 1])
    final_line_start = analysis.off.starts[end_line - 1]

    body_on_header_line = [s for s in body if s.lineno == end_line]
    suffix = final_content[colon.end[1]:]
    comments = [t for line in range(start_line, end_line + 1)
                for t in analysis.comments_by_line.get(line, [])]

    return {
        "kind": kind,
        "start_line": start_line,
        "end_line": end_line,
        "span": (start, end),
        "block_span": (line_start, last_line_end),
        "indent": analysis.lines[start_line - 1][: start - line_start],
        "one_line_body": bool(body_on_header_line),
        "suffix": suffix,
        "suffix_span": (final_line_start + colon.end[1],
                        final_line_start + len(final_content)),
        "final_content_span": (final_line_start, final_line_start + len(final_content)),
        "ending": ending,
        "comments": [analysis.off.token(t) for t in comments],
        "comment_texts": [t.string for t in comments],
        "multiline": end_line > start_line,
    }


def _control_records(analysis):
    """28as :: Return / Raise / Break / Continue."""
    records = []
    for node in ast.walk(analysis.tree):
        if not isinstance(node, (ast.Return, ast.Raise, ast.Break, ast.Continue)):
            continue
        span = analysis.off.node(node)
        records.append({
            "kind": type(node).__name__.lower(),
            "node": node,
            "span": span,
            "line": node.lineno,
            "source": analysis.code[span[0]:span[1]],
        })
    records.sort(key=lambda r: r["span"][0])
    return records


def _assignment_records(analysis):
    """28av :: non-module assignments + maximal residual operations."""
    eligible_io_ids = {id(call) for call in analysis.eligible_io}

    def structural_header_owner(node):
        for ancestor in ancestors(node):
            if isinstance(ancestor, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if direct_field_under(node, ancestor) in {"args", "returns"}:
                    return "function_class_signatures"
            if isinstance(ancestor, ast.ClassDef):
                if direct_field_under(node, ancestor) in {"bases", "keywords"}:
                    return "function_class_signatures"
            if isinstance(ancestor, ast.If):
                if direct_field_under(node, ancestor) == "test":
                    return "conditional_headers"
            if isinstance(ancestor, ast.While):
                if direct_field_under(node, ancestor) == "test":
                    return "loop_headers"
            if isinstance(ancestor, (ast.For, ast.AsyncFor)):
                if direct_field_under(node, ancestor) in {"target", "iter"}:
                    return "loop_headers"
        return None

    def classify(node):
        """28av :: classify_operation_owner"""
        header = structural_header_owner(node)
        if header is not None:
            return header
        for ancestor in ancestors(node):
            if isinstance(ancestor, ast.Call) and id(ancestor) in eligible_io_ids:
                return "io_statements"
        for ancestor in ancestors(node):
            if isinstance(ancestor, (ast.Return, ast.Raise)):
                return "return_control_transfer"
        for ancestor in ancestors(node):
            if isinstance(ancestor, ASSIGNMENT_TYPES):
                if isinstance(getattr(ancestor, "_mx_parent", None), ast.Module):
                    return "global_declarations"
                return "local_assignment_unit"
        return "residual_operation"

    local_assignments = [n for n in ast.walk(analysis.tree)
                         if isinstance(n, ASSIGNMENT_TYPES)
                         and not isinstance(getattr(n, "_mx_parent", None), ast.Module)]

    residual = [n for n in ast.walk(analysis.tree)
                if isinstance(n, OPERATION_TYPES) and classify(n) == "residual_operation"]
    residual_ids = {id(n) for n in residual}
    maximal_residual = []
    for node in residual:
        enclosing = any(isinstance(a, OPERATION_TYPES) and id(a) in residual_ids
                        for a in ancestors(node))
        if not enclosing:
            maximal_residual.append(node)

    units = ([("local_assignment", n) for n in local_assignments]
             + [("residual_operation", n) for n in maximal_residual])
    units.sort(key=lambda item: (item[1].lineno, item[1].col_offset,
                                 item[1].end_lineno, item[1].end_col_offset))

    records = []
    for kind, node in units:
        span = analysis.off.node(node)
        records.append({
            "kind": kind,
            "unit_type": type(node).__name__,
            "node": node,
            "span": span,
            "line": node.lineno,
            "source": analysis.code[span[0]:span[1]],
        })
    return records


def _whitespace_gaps(analysis, protected_by_other_categories):
    """28be :: horizontal-whitespace gaps, minus everything owned by 01-10 (Option B)."""
    tokenising = analysis.tokenising
    tokens = analysis.ws_tokens
    offsets = analysis.off

    string_and_comment = normalise([
        offsets.token(t) for t in tokens
        if t.type in {tokenize.STRING, tokenize.COMMENT}])

    full_comment_lines = set()
    for token in tokens:
        if token.type != tokenize.COMMENT:
            continue
        content, _ = split_line_content_and_ending(
            tokenising.splitlines(keepends=True)[token.start[0] - 1])
        if content[: token.start[1]].strip() == "":
            full_comment_lines.add(token.start[0])

    by_line = defaultdict(list)
    for token in tokens:
        if token.type in LAYOUT_TOKEN_TYPES:
            continue
        start, end = offsets.token(token)
        by_line[token.start[0]].append({"token": token, "start": start, "end": end})
    for line_number in by_line:
        by_line[line_number].sort(key=lambda item: (item["start"], item["end"]))

    blank = set(analysis.blank_lines)
    records = []

    for line_number, line in enumerate(analysis.lines, start=1):
        if line_number in blank or line_number in full_comment_lines:
            continue
        if line_number == analysis.mask_line:
            continue
        content, _ = split_line_content_and_ending(line)
        line_start = offsets.starts[line_number - 1]
        indent_length = len(content) - len(content.lstrip(" \t\f"))
        items = by_line.get(line_number, [])

        for match in HORIZONTAL_WHITESPACE.finditer(content):
            if match.start() < indent_length:
                continue
            start = line_start + match.start()
            end = line_start + match.end()
            if intersect([(start, end)], string_and_comment):
                continue

            left = right = None
            for item in items:
                if item["end"] <= start:
                    left = item
                    continue
                if item["start"] >= end:
                    right = item
                    break
            if left is None:
                continue

            gap = match.group(0)
            if right is None:
                preserved, preserved_index, boundary = "", None, "trailing_whitespace"
            else:
                preserved, preserved_index = minimal_preserved_whitespace(
                    gap, left["token"], right["token"])
                boundary = "inter_token_whitespace"

            spans = deletion_spans_for_gap(start, end, gap, preserved, preserved_index)
            if not spans:
                continue

            kept = subtract(spans, protected_by_other_categories)
            surrendered = subtract(spans, kept)
            if not kept:
                # Record the Option B surrender even when nothing survives, so
                # the carve-out is auditable rather than silently dropped.
                records.append({
                    "line": line_number,
                    "gap_span": (start, end),
                    "spans": [],
                    "surrendered": surrendered,
                    "boundary": "surrendered_to_lower_category",
                    "gap_text": gap,
                    "preserved": preserved,
                })
                continue

            for keep_start, keep_end in kept:
                text = analysis.code[keep_start:keep_end]
                if any(character not in " \t\f" for character in text):
                    raise OwnershipError(
                        f"non-horizontal whitespace selected at line {line_number}")
            records.append({
                "line": line_number,
                "gap_span": (start, end),
                "spans": kept,
                "surrendered": surrendered,
                "boundary": boundary,
                "gap_text": gap,
                "preserved": preserved,
            })
    return records


# --------------------------------------------------------------------------
# public entry point
# --------------------------------------------------------------------------

def compute_ownership(visible_code):
    """Compute frozen baseline ownership and the edit plan for all 11 categories.

    Returns {category_number: {"spans": [...], "edits": [...], "records": [...],
                               "option_b_carveouts": [...]}}
    """
    analysis = Analysis(visible_code)
    code = analysis.code
    result = {}
    carveouts = defaultdict(list)

    def note(losing, winning, spans, reason):
        for start, end in normalise(spans):
            carveouts[losing].append({
                "losing_category": losing,
                "winning_category": winning,
                "span": [start, end],
                "text": code[start:end],
                "reason": reason,
            })

    # ---- 09 comments (highest priority) -----------------------------------
    comment_records = analysis.comment_records()
    comment_spans = normalise([r["span"] for r in comment_records])
    result[9] = {
        "spans": [{"span": r["span"], "reason": f"{r['style']}_comment",
                   "construct": "tokenize.COMMENT", "text": code[r['span'][0]:r['span'][1]]}
                  for r in comment_records],
        "edits": [(r["span"][0], r["span"][1], "") for r in comment_records],
        "records": comment_records,
    }

    # ---- 10 blank lines ----------------------------------------------------
    blank_spans = analysis.blank_line_spans()
    result[10] = {
        "spans": [{"span": s, "reason": "baseline_blank_line",
                   "construct": "physical_line", "text": code[s[0]:s[1]],
                   "line": line_number}
                  for line_number, s in zip(analysis.blank_lines, blank_spans)],
        "edits": [(s[0], s[1], "") for s in blank_spans],
        "records": [{"line": line_number, "span": s}
                    for line_number, s in zip(analysis.blank_lines, blank_spans)],
    }

    protected_09_10 = normalise(comment_spans + blank_spans)

    # ---- 03 / 04 / 05 structural headers ----------------------------------
    header_kinds = {3: "definition", 4: "conditional", 5: "loop"}
    header_spans_by_cat = {}
    preserved_by_cat = {}
    for number, kind in header_kinds.items():
        records = _header_records(analysis, kind)
        spans, edits, preserved = [], [], []
        for record in records:
            natural = [record["span"]]
            owned = subtract(natural, protected_09_10)
            note(number, "09/10", intersect(natural, protected_09_10),
                 "comment or blank line inside a multiline header")
            for span in owned:
                spans.append({"span": span, "reason": f"{record['kind']}_header",
                              "construct": record["kind"], "text": code[span[0]:span[1]],
                              "multiline": record["multiline"]})
            header_edits, header_preserved = _header_edits(analysis, record)
            edits.extend(header_edits)
            preserved.extend(header_preserved)
        header_spans_by_cat[number] = normalise([s["span"] for s in spans])
        preserved_by_cat[number] = preserved
        result[number] = {"spans": spans, "edits": edits, "records": records,
                          "destroyed_spans": _destroyed(edits, preserved)}

    all_header_spans = normalise(sum(header_spans_by_cat.values(), []))

    # ---- 06 I/O ------------------------------------------------------------
    io_spans, io_edits = [], []
    for call in analysis.maximal_io:
        natural = [analysis.off.node(call)]
        owned = subtract(natural, protected_09_10)
        note(6, "09/10", intersect(natural, protected_09_10),
             "comment or blank line inside a multiline I/O call")
        for span in owned:
            io_spans.append({"span": span, "reason": "maximal_io_call",
                             "construct": f"Call:{call_name(call.func)}",
                             "text": code[span[0]:span[1]],
                             "multiline": call.end_lineno > call.lineno})
            io_edits.append((span[0], span[1], ""))
    io_owned = normalise([s["span"] for s in io_spans])
    result[6] = {"spans": io_spans, "edits": io_edits,
                 "records": [{"callee": call_name(c.func), "span": analysis.off.node(c)}
                             for c in analysis.maximal_io],
                 "excluded": [{"callee": call_name(c.func), "owner": owner}
                              for c, owner in analysis.excluded_io]}

    # ---- 01 imports --------------------------------------------------------
    import_records = _import_records(analysis)
    spans, edits, preserved = [], [], []
    for record in import_records:
        if record["comment_span"]:
            preserved.append(record["comment_span"])
        if record["structural_pass"] or record["comment_span"]:
            preserved.append(record["indent_span"])
        if record["structural_pass"]:
            natural = [(record["node_span"][0], record["content_span"][1])]
            replacement = record["indent"] + "pass"
            if record["comment_span"]:
                replacement += "  " + record["comment_text"]
            edits.append((record["content_span"][0], record["content_span"][1], replacement))
            reason = "import_removed_structural_pass_inserted"
        elif record["comment_span"]:
            natural = [(record["node_span"][0], record["comment_span"][0]),
                       (record["comment_span"][1], record["content_span"][1])]
            replacement = record["indent"] + record["comment_text"]
            edits.append((record["content_span"][0], record["content_span"][1], replacement))
            reason = "import_removed_comment_preserved"
        else:
            natural = [record["line_span"]]
            edits.append((record["line_span"][0], record["line_span"][1], ""))
            reason = "import_line_deleted"
        owned = subtract(natural, protected_09_10)
        note(1, "09/10", intersect(natural, protected_09_10), "comment on an import line")
        for span in owned:
            spans.append({"span": span, "reason": reason, "construct": "Import",
                          "text": code[span[0]:span[1]], "line": record["line"]})
    import_owned = normalise([s["span"] for s in spans])
    preserved_by_cat[1] = preserved
    result[1] = {"spans": spans, "edits": edits, "records": import_records,
                 "destroyed_spans": _destroyed(edits, preserved)}

    # ---- 02 globals (Option B: yields to 06) -------------------------------
    global_records = _global_records(analysis)
    spans, edits, preserved = [], [], []
    for record in global_records:
        if record.get("comment_span"):
            preserved.append(record["comment_span"])
        natural = [record["span"]]
        contained_io = intersect(natural, io_owned)
        blocked = normalise(protected_09_10 + contained_io)
        owned = subtract(natural, blocked)
        note(2, "09/10", intersect(natural, protected_09_10), "comment or blank line")
        note(2, "06", contained_io,
             "I/O call inside a module-level assignment; Option B gives it to category 06")

        if contained_io:
            # Fall back to the 07/08 mechanism: non-whitespace only, carve-outs preserved.
            runs = non_whitespace_runs(code, record["span"][0], record["span"][1], blocked)
            owned = normalise(runs)
            edits.extend((start, end, "") for start, end in owned)
            reason = "global_removed_io_preserved"
        elif record["kind"] == "single" and record["comment_span"]:
            edits.append((record["content_span"][0], record["content_span"][1],
                          record["comment_text"]))
            reason = "globals_removed_comment_preserved"
        else:
            edits.extend((start, end, "") for start, end in owned)
            reason = ("multiline_global_deleted" if record["kind"] == "multiline"
                      else "global_line_deleted")
        for span in owned:
            spans.append({"span": span, "reason": reason, "construct": "ModuleAssign",
                          "text": code[span[0]:span[1]], "line": record["line"]})
    global_owned = normalise([s["span"] for s in spans])
    preserved_by_cat[2] = preserved
    result[2] = {"spans": spans, "edits": edits, "records": global_records,
                 "destroyed_spans": _destroyed(edits, preserved)}

    # ---- 07 return / control transfer -------------------------------------
    higher_than_07 = normalise(protected_09_10 + all_header_spans + io_owned
                               + import_owned + global_owned)
    control_records = _control_records(analysis)
    spans, edits = [], []
    for record in control_records:
        start, end = record["span"]
        runs = non_whitespace_runs(code, start, end, higher_than_07)
        note(7, "03/04/05/06/09/10", intersect([record["span"]], higher_than_07),
             "carve-out inside a control-transfer statement")
        for span in normalise(runs):
            spans.append({"span": span, "reason": f"{record['kind']}_payload",
                          "construct": record["kind"], "text": code[span[0]:span[1]],
                          "line": record["line"]})
            edits.append((span[0], span[1], ""))
    control_owned = normalise([s["span"] for s in spans])
    result[7] = {"spans": spans, "edits": edits, "records": control_records}

    # ---- 08 assignments / operations (residual) ---------------------------
    higher_than_08 = normalise(higher_than_07 + control_owned)
    assignment_records = _assignment_records(analysis)
    spans, edits = [], []
    for record in assignment_records:
        start, end = record["span"]
        runs = non_whitespace_runs(code, start, end, higher_than_08)
        for span in normalise(runs):
            spans.append({"span": span, "reason": f"{record['kind']}",
                          "construct": record["unit_type"], "text": code[span[0]:span[1]],
                          "line": record["line"]})
            edits.append((span[0], span[1], ""))
    assignment_owned = normalise([s["span"] for s in spans])
    result[8] = {"spans": spans, "edits": edits, "records": assignment_records}

    # ---- 11 whitespace (loses to everything) ------------------------------
    # Option B, completed.  Category 11 must yield not only the characters other
    # categories OWN but also the characters their transformations DESTROY -- a
    # whole-line header deletion removes post-colon whitespace that lies outside
    # the header's ownership span.  v1 subtracted only the owned spans, which let
    # 13 of 616 variants (56-task build) destroy category-11 characters.
    destroyed_by_others = []
    for other in (1, 2, 3, 4, 5):
        destroyed_by_others.extend(result[other]["destroyed_spans"])

    everything_else = normalise(higher_than_08 + assignment_owned
                                + destroyed_by_others + [analysis.mask_span])
    gap_records = _whitespace_gaps(analysis, everything_else)
    spans, edits = [], []
    for record in gap_records:
        for span in record["spans"]:
            spans.append({"span": span, "reason": record["boundary"],
                          "construct": "horizontal_whitespace",
                          "text": code[span[0]:span[1]], "line": record["line"]})
            edits.append((span[0], span[1], ""))
        note(11, "01-10", record["surrendered"],
             "whitespace inside a span owned by a lower-numbered category")
    result[11] = {"spans": spans, "edits": edits, "records": gap_records}

    # ---- finalise ----------------------------------------------------------
    for number in result:
        result[number].setdefault(
            "destroyed_spans",
            normalise([(start, end) for start, end, _ in result[number]["edits"]]))
        result[number]["option_b_carveouts"] = carveouts.get(number, [])
        result[number]["category_number"] = number
        result[number]["category_name"] = CATEGORY_NAME[number]
        result[number]["variant"] = VARIANT_NAME[number]
        result[number]["owned_spans"] = normalise([s["span"] for s in result[number]["spans"]])
        result[number]["owned_span_count"] = len(result[number]["spans"])
        result[number]["owned_byte_count"] = total(result[number]["owned_spans"])

    _assert_mask_protected(result, analysis.mask_span)
    return analysis, result


def _header_edits(analysis, record):
    """28s/28w/28p line actions: delete the header lines; keep an inline body or comment.

    Returns (edits, preserved_source_spans).  The preserved spans are the source
    ranges that the replacement re-emits verbatim -- the structural indentation,
    an inline body, a retained comment and the line ending.  Everything else in
    the deleted lines is genuinely destroyed, which is what category 11 must
    yield under Option B.
    """
    edits = []
    for line_number in range(record["start_line"], record["end_line"]):
        start, end = analysis.off.physical_line(line_number)
        edits.append((start, end, ""))

    start, end = analysis.off.physical_line(record["end_line"])
    content_start, content_end = record["final_content_span"]
    ending_span = (content_end, content_end + len(record["ending"]))
    indent_span = (record["block_span"][0], record["block_span"][0] + len(record["indent"]))

    preserved = []
    if record["one_line_body"]:
        replacement = record["indent"] + record["suffix"].lstrip() + record["ending"]
        lead = len(record["suffix"]) - len(record["suffix"].lstrip())
        preserved = [indent_span,
                     (record["suffix_span"][0] + lead, record["suffix_span"][1]),
                     ending_span]
    elif record["comment_texts"]:
        replacement = record["indent"] + record["comment_texts"][-1] + record["ending"]
        preserved = [indent_span, record["comments"][-1], ending_span]
    else:
        replacement = ""

    edits.append((start, end, replacement))
    return edits, preserved


def _destroyed(edits, preserved):
    """Source characters an edit plan actually removes: edit spans minus re-emitted text."""
    return subtract([(start, end) for start, end, _ in edits], preserved)


def _assert_mask_protected(result, mask_span):
    for number, payload in result.items():
        hit = intersect(payload["owned_spans"], [mask_span])
        if hit:
            raise OwnershipError(
                f"category {number:02d} ownership intersects the [MASK] span at {hit}")


def transform(visible_code, ownership, category_number):
    """Apply exactly one category's edit plan to the baseline visible code."""
    edits = ownership[category_number]["edits"]
    for left, right in zip(sorted(edits), sorted(edits)[1:]):
        if left[1] > right[0]:
            raise OwnershipError(
                f"category {category_number:02d} has overlapping edits {left} / {right}")
    out = apply_edits(visible_code, edits)
    if out.count(MASK) != 1:
        raise OwnershipError(
            f"category {category_number:02d} changed the [MASK] count to {out.count(MASK)}")
    return out


def pairwise_overlaps(ownership):
    """Return [(a, b, [spans])] for every category pair sharing at least one character."""
    violations = []
    numbers = sorted(ownership)
    for index, left in enumerate(numbers):
        for right in numbers[index + 1:]:
            shared = intersect(ownership[left]["owned_spans"], ownership[right]["owned_spans"])
            if shared:
                violations.append((left, right, shared))
    return violations
