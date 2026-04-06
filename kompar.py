class LoadBalancer:
    def __init__(self, servers):
        self.servers = servers
        self.index = 0

    def get_next_server(self):
        server = self.servers[self.index]
        self.index = (self.index + 1) % len(self.servers)
        return server

servers = ["Server1", "Server2", "Server3"]

lb = LoadBalancer(servers)

for i in range(10):
    server = lb.get_next_server()
    print(f"Request {i+1} -> {server}")