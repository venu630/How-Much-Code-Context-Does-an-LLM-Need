#!/usr/bin/env python3
import sys
import copy

line = sys.stdin.readline() 

faces = []

def anydup(thelist): 
    seen = set() 
    for x in thelist: 
        if x in seen: 
            return True 
        seen.add(x) 
    return False

while(True):
    line = sys.stdin.readline() 
    if not line:
        break
    line = line.rstrip('\r\n')
    faces.append(line.split())

Looking at the code, I need to understand what the [MASK] section does.

The code after [MASK] normalizes the last dice (`face`) by rotating it so that face[0] and face[1] reach some canonical form. Then it normalizes all other dices relative to the last one.

The [MASK] should initialize `face` to the last element of `faces` and start the normalization process for it.

Looking at the pattern after [MASK]:
- It loops trying to make `face[0] != face[1]` (breaking when they differ)
- This suggests it's trying to orient the dice to a canonical position

The [MASK] should set `face = faces[-1]` and begin the normalization. Looking at the loop structure, the first loop checks `face[0] != face[1]` and rotates, then the second loop does another rotation type. This is normalizing the last face.

face = faces[-1]
for i in range(5):
    if face[0] != face[1]:
        break
    face_old = copy.deepcopy(face)
    face[0] = face_old[1]
    face[1] = face_old[5]
    face[2] = face_old[2]
    face[3] = face_old[3]
    face[4] = face_old[0]
    face[5] = face_old[4]
for i in range(5):
    if face[0] != face[1]:
        break
    face_old = copy.deepcopy(face)
    face[0] = face_old[3]
    face[1] = face_old[1]
    face[2] = face_old[0]
    face[3] = face_old[5]
    face[4] = face_old[4]
    face[5] = face_old[2]

for j in range(len(faces) - 1):
    face  = faces[j]
    face2 = faces[-1]
    for i in range(5):
        if face[1] == face2[1]:
            break
        face_old = copy.deepcopy(face)
        face[0] = face_old[1]
        face[1] = face_old[5]
        face[2] = face_old[2]
        face[3] = face_old[3]
        face[4] = face_old[0]
        face[5] = face_old[4]
    else:
        face_old = copy.deepcopy(face)
        face[0] = face_old[3]
        face[1] = face_old[1]
        face[2] = face_old[0]
        face[3] = face_old[5]
        face[4] = face_old[4]
        face[5] = face_old[2]
    for i in range(5):
        if face[1] == face2[1]:
            break
        face_old = copy.deepcopy(face)
        face[0] = face_old[1]
        face[1] = face_old[5]
        face[2] = face_old[2]
        face[3] = face_old[3]
        face[4] = face_old[0]
        face[5] = face_old[4]
    for i in range(5):
        if face[0] == face2[0]:
            break
        face_old = copy.deepcopy(face)
        face[0] = face_old[3]
        face[1] = face_old[1]
        face[2] = face_old[0]
        face[3] = face_old[5]
        face[4] = face_old[4]
        face[5] = face_old[2]

#for f in faces:
#    print(f)

if any(faces.count(x) > 1 for x in faces):
    print("No")
else:
    print("Yes")



