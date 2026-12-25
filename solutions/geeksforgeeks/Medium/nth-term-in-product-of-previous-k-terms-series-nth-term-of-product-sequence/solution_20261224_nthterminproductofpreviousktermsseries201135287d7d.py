class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        k = len(arr)
        if n < k:
            return arr[n] % MOD

        in_stack = []
        out_stack = []

        def push(val: int) -> None:
            val %= MOD
            prod = (val * in_stack[-1][1]) % MOD if in_stack else val
            in_stack.append((val, prod))

        def pop() -> None:
            if not out_stack:
                while in_stack:
                    val, _ = in_stack.pop()
                    prod = (val * out_stack[-1][1]) % MOD if out_stack else val
                    out_stack.append((val, prod))
            out_stack.pop()

        for num in arr:
            push(num)

        term = 0
        for _ in range(k, n + 1):
            in_prod = in_stack[-1][1] if in_stack else 1
            out_prod = out_stack[-1][1] if out_stack else 1
            term = (in_prod * out_prod) % MOD
            pop()
            push(term)

        return term
