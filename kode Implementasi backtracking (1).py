
class KnapsackDP:

    def __init__(self, items, capacity):
        self.items = items
        self.capacity = int(capacity * 10)   # ubah ke satuan 0.1 kg
        self.n = len(items)
        self.dp = []
        self.selected = []

    def solve(self):
        # inisialisasi tabel DP
        self.dp = [[0 for _ in range(self.capacity + 1)]
                   for _ in range(self.n + 1)]

        # isi tabel DP
        for i in range(1, self.n + 1):
            name, weight = self.items[i - 1]
            w_item = int(weight * 10)

            for w in range(self.capacity + 1):
                if w_item <= w:
                    self.dp[i][w] = max(
                        self.dp[i - 1][w],
                        self.dp[i - 1][w - w_item] + w_item
                    )
                else:
                    self.dp[i][w] = self.dp[i - 1][w]

        # backtracking
        self.selected = []
        w = self.capacity

        for i in range(self.n, 0, -1):
            if self.dp[i][w] != self.dp[i - 1][w]:
                self.selected.append(self.items[i - 1])
                w -= int(self.items[i - 1][1] * 10)

        self.selected.reverse()

        return self.dp[self.n][self.capacity] / 10

    def print_result(self):
        max_weight = self.solve()

        print("\nHASIL OPTIMASI MUATAN MOBIL PICK-UP")
        print("---------------------------------")
        print(f"Kapasitas maksimum : {self.capacity / 10:.1f} kg")
        print(f"Total berat terpakai: {max_weight:.1f} kg")
        print(f"Jumlah item dipilih : {len(self.selected)}")

        print("\nItem yang dimuat:")
        total = 0
        for i, (name, weight) in enumerate(self.selected, 1):
            print(f"{i}. {name} ({weight} kg)")
            total += weight

        print(f"\nTotal berat akhir: {total:.1f} kg")


def main():

    items = [
        ("Router Outdoor", 6.0),
        ("Switch Jaringan", 7.0),
        ("Kabel Fiber Optik", 10.0),
        ("Access Point Long Range", 8.0),
        ("Modem Backup", 4.0),
        ("UPS Mini", 9.0),
        ("Tangga Lipat Teknisi", 15.0),
        ("Toolkit Crimping", 5.0),
        ("Antena Directional", 11.0),
        ("Power Injector PoE", 3.0)
    ]

    capacity = 30  # kg

    print("DATA PERALATAN JARINGAN")
    print("----------------------")
    for i, (name, weight) in enumerate(items, 1):
        print(f"{i}. {name} - {weight} kg")
    print(f"Kapasitas pick-up: {capacity} kg")

    knapsack = KnapsackDP(items, capacity)
    knapsack.print_result()


if __name__ == "__main__":
    main()
