import os

LINE = "03:00 status: long -6.8%, liquidation 11% away. I keep refreshing the chart in case the loss is just buffering."

def main():
    assert 1 <= len(LINE) <= 140
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

if __name__ == "__main__":
    main()
