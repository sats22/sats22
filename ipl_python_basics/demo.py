"""Demo script: explain IPL cricket using Python basics."""

from framework import IPLBasicsFramework


def main() -> None:
    print("=== IPL + Python Basics Demo ===")

    # 1) Create framework object (class + object basics)
    app = IPLBasicsFramework()

    # 2) Add sample stats (function calls, variables, integers)
    app.add_player_stats("CSK", "Ruturaj Gaikwad", runs=67, balls=43)
    app.add_player_stats("CSK", "Shivam Dube", runs=35, balls=20)
    app.add_player_stats("MI", "Rohit Sharma", runs=52, balls=34)
    app.add_player_stats("MI", "Suryakumar Yadav", runs=44, balls=24)
    app.add_player_stats("RCB", "Virat Kohli", runs=78, balls=49)

    # 3) Print teaching summary (loops + dictionaries + string formatting)
    print("\n--- Team Summary ---")
    print(app.summary())

    # 4) List output for points table view
    print("\n--- Teaching Points Table (by total runs) ---")
    table = app.points_table_view()

    for index, row in enumerate(table, start=1):
        print(f"{index}. {row['team']} - {row['runs']} runs")


if __name__ == "__main__":
    main()
