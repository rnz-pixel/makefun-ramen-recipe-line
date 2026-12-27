"""One-line ramen: 500ml broth, tare in the bowl first, butter finish."""

from pathlib import Path

LINE = "Simmer 500ml water+1 cube,10g ginger,2 garlic,2 scallion whites 8m; tare in bowl:2T miso,1t soy,1t chili crisp; add broth+120g noodles(2m30s),top 6m egg,corn,greens,10g butter; glossy spicy slurp."

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE, encoding="utf-8")
