from concurrent.futures import ProcessPoolExecutor

def work(n):
    return sum(i*i for i in range(n))

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(work,[1000000]*4)))
