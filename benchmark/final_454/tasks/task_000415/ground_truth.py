            if ret_return is None:
                stack.append( (v, v_par, i, ret_onloop) )
                stack.append( (e_local[0], v, 0, e_init) )
                continue
            
            elif ret_return is not None:
                dp_es_vwise[v][i] = lift(ret_return, e_local[1])
                ret_return = None
                ret_onloop = merge(ret_onloop, dp_es_vwise[v][i])
                
                stack.append((v, v_par, i+1, ret_onloop ) )
