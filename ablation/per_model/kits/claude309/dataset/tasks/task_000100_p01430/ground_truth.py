        if v in e[u] and u in e[v]:
            e[u].remove(v)
            e[v].remove(u)
            # print('dele',[sorted(e[i]) for i in range(1,self.N)])
        elif v in e[u]:
            e[u].remove(v)
            self.del_path_st(v, u, s, t)
            # print('dele',[sorted(e[i]) for i in range(1,self.N)])
        else:
            e[v].remove(u)
            self.del_path_st(u, v, s, t)
