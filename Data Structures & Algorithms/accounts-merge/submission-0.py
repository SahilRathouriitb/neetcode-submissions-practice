class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph = dict()

        for i in range(len(accounts)):

            for j in range(1, len(accounts[i])):

                if accounts[i][j] not in graph:
                    graph[accounts[i][j]] = []
                    graph[accounts[i][j]] = accounts[i]

                elif accounts[i][j] in graph:
                    graph[accounts[i][j]] = graph[accounts[i][j]] + accounts[i][1:]



        # Dfs Approach:
        tracker = set()
        output = list()

        for k in graph:
            if k in tracker:
                continue
            
            response = self.dfs(k, graph, tracker, set())
            ok = list(response)
            ok.sort()
            final = [graph[k][0]] + ok
            output.append(final)
        return output


    def dfs(self, k, graph, tracker, response):
        tracker.add(k)
        response.add(k)
        for i in range(1, len(graph[k])):

            if graph[k][i] in tracker:
                continue
            self.dfs(graph[k][i], graph,tracker, response)

        #print(response)
        return response

        