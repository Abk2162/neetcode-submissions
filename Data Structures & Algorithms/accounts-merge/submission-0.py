class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        check = {}
        adj = defaultdict(list)

        for i, account in enumerate(accounts):
            for mail in account[1:]:
                if mail in check:
                    prev_i = check[mail]
                    adj[i].append(prev_i)
                    adj[prev_i].append(i)
                else:
                    check[mail] = i

        visit = set()

        def dfs(i, emails):
            visit.add(i)
            emails.update(accounts[i][1:])
            for nei in adj[i]:
                if nei not in visit:
                    dfs(nei, emails)

        res = []
        for i in range(len(accounts)):
            if i not in visit:
                emails = set()
                dfs(i, emails)
                res.append([accounts[i][0]] + sorted(emails))

        return res