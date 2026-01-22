from typing import List, Tuple


def get_best_up_to_100_credits(
    items: List[Tuple[int, float, str]], target: int = 100
) -> Tuple[float, int, List[str]]:
    """
    0/1 Knapsack implementation to get best upto 100 credits.
    Returns: (total_weighted_sum, total_credits_used, selected_module_codes)
    """
    n = len(items)

    # initalize a 2D matrix where dp[i][w] represents the maximum weighted sum achievable using the first i items with a total credit capacity of w

    dp = [[0.0] * (target + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        credits, mark, _ = items[i - 1]
        weighted_val = credits * mark

        for w in range(target + 1):
            dp[i][w] = dp[i - 1][w]

            if w >= credits:
                cand = dp[i - 1][w - credits] + weighted_val

                if cand > dp[i][w]:
                    dp[i][w] = cand

    selected_modules = []
    curr_w = target
    used_credits = 0
    eps = 1e-9

    for i in range(n, 0, -1):
        credits, mark, code = items[i - 1]
        weighted_val = credits * mark
        if curr_w >= credits:
            if abs(dp[i][curr_w] - (dp[i - 1][curr_w - credits] + weighted_val)) < eps:
                selected_modules.append(code)
                used_credits += credits
                curr_w -= credits

    selected_modules.reverse()
    return dp[n][target], used_credits, selected_modules
