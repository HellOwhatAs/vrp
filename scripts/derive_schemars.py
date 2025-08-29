import glob

LEFT, RIGHT = "#[derive(", ")]"
SERDE = "serde.workspace = true"
SCHEMARS = "schemars.workspace = true"

for file in glob.glob("**/Cargo.toml", recursive=True):
    if file.startswith("experiments"):
        continue

    with open(file, "r", encoding="utf-8") as f:
        src = f.read()

    if SERDE in src and SCHEMARS not in src:
        src = src.replace(SERDE, SERDE + "\n" + SCHEMARS)
        with open(file, "w", encoding="utf-8") as f:
            f.write(src)

for file in glob.glob("**/*.rs", recursive=True):
    if file.startswith("experiments"):
        continue
    with open(file, "r", encoding="utf-8") as f:
        src = f.read()
        lines = src.splitlines()
        modified = False

    for i, line in enumerate(lines):
        line = line.strip()
        if line.startswith(LEFT) and line.endswith(RIGHT):
            traits = line[len("#[derive(") : -len(")]")].replace(" ", "").split(",")
            if "Deserialize" in traits and "schemars::JsonSchema" not in traits:
                traits.append("schemars::JsonSchema")
                lines[i] = f"#[derive({', '.join(traits)})]"
                modified = True

    if modified:
        with open(file, "w", encoding="utf-8") as f:
            f.write("".join(line + "\n" for line in lines))
