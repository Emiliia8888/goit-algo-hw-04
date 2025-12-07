import timeit
import copy

import pandas as pd

from data_factory import random_data, sorted_data, reversed_data, nearly_sorted_data
from sorting import merge_sort, timsort, insertion_sort


def benchmark_sort(sort_func, data_factory, repeat=3):
    def wrapper():
        arr = copy.deepcopy(data_factory())
        sort_func(arr)
    return min(timeit.repeat(wrapper, number=1, repeat=repeat))


if __name__ == "__main__":
    sizes = [1000, 5000, 10000]
    data_types = [
        (random_data, "Random"),
        (sorted_data, "Sorted"),
        (reversed_data, "Reversed"),
        (nearly_sorted_data, "Nearly Sorted")
    ]
    sorts = [
        (insertion_sort, "Insertion Sort"),
        (merge_sort, "Merge Sort"),
        (timsort, "Timsort (Python built-in)")
    ]

    results = []
    for n in sizes:
        for data_gen, label in data_types:
            scenario_name = f"N={n}, {label}"
            result_dict: dict[str, str|float] = {"Scenario": scenario_name}
            for sort_func, sort_name in sorts:
                try:
                    t = benchmark_sort(sort_func, lambda: data_gen(n))
                    result_dict[sort_name] = t * 1000 # ms
                    print(".", end="", flush=True)
                except Exception as e:
                    result_dict[sort_name] = "x"
            results.append(result_dict)
    print("\nTimes in MS")

    df = pd.DataFrame(results)
    for col in df.columns[1:]:
        df[col] = df[col].round(6)

    print(df.to_string(index=False))

