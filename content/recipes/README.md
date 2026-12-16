# Receptes ar Lienas Medus maisījumiem

13 recipes, one for each honey mix in the shop. Source of truth: `recipes.json`.
`python3 content/recipes/build.py` turns it into ready-to-paste article bodies in `html/`.

## Publishing a recipe in Shopify

1. **Online Store → Blog posts → Manage blogs**: create a blog called **Receptes** (handle `receptes`). The blog page shows tabs for *Blogs* (`blogs`) and *Receptes*; change them in the theme editor under Blog → Tab blocks.
2. **Add blog post**, title from the table below, blog *Receptes*.
3. In the content editor click **Show HTML** (`<>`) and paste the matching file from `html/`.
4. **Tags**: add the `produkts-…` tag from the table. It shows the honey mix as a buy card beside the recipe.
   Add a few topic tags too (e.g. `deserti`, `ziema`); they are listed in `recipes.json`.
5. **Theme template**: choose `recipe`.
6. Add a featured image (illustration or photo) and set the URL handle from the table.
7. Point the "Receptes" button on the home page (Big statement section) to `/blogs/receptes`.

| Recipe | Mix | Tag | URL handle |
|---|---|---|---|
| Zelta piens ar Spēka Bumbu | Spēka Bumba | `produkts-speka-bumba` | `zelta-piens-ar-speka-bumbu` |
| Cepti āboli ar riekstiem un Ziemassvētku medu | Ziemassvētku | `produkts-ziemassvetku` | `cepti-aboli-ar-ziemassvetku-medu` |
| Biezpiena pankūciņas ar Saldo Maģiju | Saldā Maģija | `produkts-salda-magija` | `biezpiena-pankucinas-ar-saldo-magiju` |
| Enerģijas bumbiņas ar kaņepju un linsēklu medu | Kaņepes & Linsēklas | `produkts-kanepes-linseklas` | `energijas-bumbinas-ar-kanepem-un-linseklam` |
| Zemeņu un rabarberu drupaču pīrāgs ar vīgriezes medu | Vīgrieze | `produkts-vigrieze` | `zemenu-un-rabarberu-drupacu-pirags-ar-vigriezi` |
| Cepti burkāni ar kliņģerīšu medu un fetu | Kliņģerīte | `produkts-klingerite` | `cepti-burkani-ar-klingerisu-medu-un-fetu` |
| Kadiķogu medū glazēta cūkgaļas fileja | Kadiķoga | `produkts-kadikoga` | `kadikogu-medu-glazeta-cukgalas-fileja` |
| Vistas ciskas ar salvijas medu un citronu | Salvija | `produkts-salvija` | `vistas-ciskas-ar-salvijas-medu-un-citronu` |
| Lavandas medus sviesta cepumi | Lavanda | `produkts-lavanda` | `lavandas-medus-sviesta-cepumi` |
| Lasis ingvera medus glazūrā | Ingvers | `produkts-ingvers` | `lasis-ingvera-medus-glazura` |
| Kumelīšu medus panna cotta | Kumelīte | `produkts-kumelite` | `kumelisu-medus-panna-cotta` |
| Cepts kamambērs ar čili, kanēli un riekstiem | Čili un Kanēlis | `produkts-cili-un-kanelis` | `cepts-kamambers-ar-cili-un-kaneli` |
| Piparmētru medus limonāde | Piparmētra | `produkts-piparmetra` | `piparmetru-medus-limonade` |
