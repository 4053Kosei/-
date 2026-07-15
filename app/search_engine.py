from itertools import product
from compatibility import check

def search(parts, budget):

    best_build = None
    best_price = -1

    for cpu, gpu, mb, mem, ssd in product(

        parts["cpu"],
        parts["gpu"],
        parts["motherboard"],
        parts["memory"],
        parts["ssd"]

    ):

        build = {
            "cpu": cpu,
            "gpu": gpu,
            "motherboard": mb,
            "memory": mem,
            "ssd": ssd
        }

        if not check(build):
            continue

        total = sum(
            p.price
            for p in build.values()
        )

        if total > budget:
            continue

        if total > best_price:
            best_price = total
            best_build = build

    return best_build