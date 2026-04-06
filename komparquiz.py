from multiprocessing import Pool, cpu_count

def process_data(x):
    print(f"Processing {x} on different core")
    return x * x

if __name__ == "__main__":
    data = list(range(1, 11))

    print("Jumlah core CPU:", cpu_count())

    with Pool(cpu_count()) as p:
        result = p.map(process_data, data)

    print("Hasil akhir:", result)