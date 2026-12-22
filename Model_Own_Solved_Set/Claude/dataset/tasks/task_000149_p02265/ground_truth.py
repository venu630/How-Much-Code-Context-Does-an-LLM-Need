if __name__ == "__main__":
    n = int(input())
    li = LinkedList()
    for i in range(n):
        cmd = input().split()
        if cmd[0] == "insert":
            li.insert(cmd[1])
        elif cmd[0] == "delete":
            li.delete(cmd[1])
        elif cmd[0] == "deleteFirst":
            li.deleteFirst()
        elif cmd[0] == "deleteLast":
            li.deleteLast()
    
    li.puts()
