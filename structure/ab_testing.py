from scipy.stats import ttest_ind
import numpy as np

def run_ab_testing(group_a_return, group_b_return):
    t_stat, p_value = ttest_ind(group_a_return, group_b_return)

    mean_a = np.mean(group_a_return)
    mean_b = np.mean(group_b_return)

    if p_value <0.05:
        if mean_a > mean_b:
            decision = "Group A performs better"
        else:
            decision = "Group B performs better"

    else:
        decision = "No statistically significant difference"

    return {
        "t_statistic": t_stat,
        "p_value": p_value,
        "decision": decision,
        "mean_a": mean_a,
        "mean_b": mean_b,
    }