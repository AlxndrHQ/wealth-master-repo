# Power & Compute

Data centers and the grid across Virginia, Maryland, West Virginia and Pennsylvania. Live at https://alxndrhq.github.io/wealth-master-repo/power-and-compute/

## Update it

1. Edit the JSON in `data/`. Never hand-edit the block between `/*DATA-START*/` and `/*DATA-END*/` in `index.html`.
2. Run `python3 power-and-compute/tools/build.py`. It checks every row, then embeds the data in `index.html`.
3. Commit `data/` and `index.html` together and push to `main`.

Every row keeps the same fields as its neighbors, a unique `key`, and an https `url` to the source of the claim.

| File | What it holds |
|---|---|
| `updates` | The "Latest on power and permits" list. Newest 12 rows |
| `meta` | `updated`: date of the last weekly review |
| `energy` | Plants, lines, substations, pipelines. `pts` is a JSON string of `[lat, lon]` pairs: one for a site, two or more for a line. `cos` holds company ids from `companies` |
| `projects`, `permits`, `counties` | Data center campuses, decisions, and each county's rules |
| `dates` | Upcoming events. `sort` is a sortable date |
| `queue`, `auctions`, `pjm`, `friction` | The PJM grid: supply in line, auction results, how it affects data centers, objections |
| `flows`, `companies`, `buyers`, `fabs` | Power contracts, energy companies, tech buyers, chip fabs. `buyers.id` and `fabs.semi` are company ids on the Semiconductor Earnings site |
| `loudoun`, `facts`, `balance` | Figures behind the smaller charts |
| `geo`, `grid_plants`, `grid_lines`, `utilities` | Bulk federal data. Leave these alone in weekly updates |

County names are written `Loudoun, VA`. Several in one row are joined with `; `.

## Two looks, one set of data

`index.html` is the main page, in the Algos & Co. slide style (gradient headlines, graph paper, line drawings). `classic.html` is the same page in the original serif look, kept as a fallback. `tools/build.py` embeds `data/*.json` in both. If a fixed sentence outside the DATA markers has to change, change it in both files. `blueprint.html` only redirects to the main page. Frozen copies are in `../archive/`.
