from pathlib import Path

LINE = "Simmer 1L water+2 stock cubes,ginger,garlic,scallion 10m; whisk 2T miso,1T tahini,1t chili crisp,1t soy(tare); boil 120g noodles 2m30s,add broth; top 6m egg,chashu,corn,scallion; torch corn-butter."

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE, encoding="utf-8")
