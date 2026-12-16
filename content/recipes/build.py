"""Turn recipes.json into Shopify article bodies (html/<handle>.html) and a Markdown overview.

Run: python3 content/recipes/build.py
"""
import html, json, pathlib

here = pathlib.Path(__file__).parent
recipes = json.loads((here / "recipes.json").read_text(encoding="utf-8"))
out = here / "html"
out.mkdir(exist_ok=True)
e = html.escape

for r in recipes:
    parts = [f"<p>{e(r['intro'])}</p>",
             '<ul class="recipe-facts">'
             f"<li>⏱ {e(r['time'])}</li><li>🍽 {e(r['servings'])}</li>"
             f"<li>🍯 {e(r['mix_title'])}</li></ul>",
             "<h2>Sastāvdaļas</h2>",
             "<ul>" + "".join(f"<li>{e(i)}</li>" for i in r["ingredients"]) + "</ul>",
             "<h2>Pagatavošana</h2>",
             "<ol>" + "".join(f"<li>{e(s)}</li>" for s in r["steps"]) + "</ol>",
             f'<p class="recipe-tip"><strong>Padoms:</strong> {e(r["tip"])}</p>']
    (out / f"{r['handle']}.html").write_text("\n".join(parts) + "\n", encoding="utf-8")

print(f"{len(recipes)} recipes written to {out}")
