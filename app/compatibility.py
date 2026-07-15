def check(build):

    cpu = build["cpu"]
    gpu = build["gpu"]
    mb = build["motherboard"]
    memory = build["memory"]
    ssd = build["ssd"]

    # CPUソケット
    if cpu.spec["socket"] != mb.spec["socket"]:
        return False

    # DDR規格
    if memory.spec["type"] != mb.spec["memory_type"]:
        return False

    # PCIeは警告だけなので今回は無視

    return True