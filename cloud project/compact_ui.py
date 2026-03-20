import re

def patch_file():
    filepath = r"c:\Users\Asus\cloud project\frontend\index.html"
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. CSS Variables
    html = html.replace('--sidebar-width: 250px;', '--sidebar-width: 200px;')

    # 2. Grid styling
    html = re.sub(
        r'\.grid-3 \{\s*display: grid;\s*grid-template-columns: repeat\(auto-fit, minmax\(250px, 1fr\)\);\s*gap: 24px;\s*\}', 
        r'.grid-3 {\n            display: grid;\n            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));\n            gap: 12px;\n        }', html
    )
    html = re.sub(
        r'\.grid-2 \{\s*display: grid;\s*grid-template-columns: repeat\(auto-fit, minmax\(300px, 1fr\)\);\s*gap: 24px;\s*\}', 
        r'.grid-2 {\n            display: grid;\n            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));\n            gap: 12px;\n        }', html
    )

    # 3. Margins & Padding
    html = html.replace('.mb-24 { margin-bottom: 16px; }', '.mb-24 { margin-bottom: 12px; }')
    html = html.replace('.mb-40 { margin-bottom: 24px; }', '.mb-40 { margin-bottom: 20px; }')
    html = re.sub(
        r'font-size: 1\.5rem;\s*font-weight: 600;\s*margin-bottom: 20px;', 
        r'font-size: 1.2rem;\n            font-weight: 600;\n            margin-bottom: 12px;', html
    )
    html = re.sub(
        r'\.card \{\s*background-color: var\(--bg-panel\);\s*border: 1px solid var\(--border\);\s*border-radius: 8px;\s*padding: 16px;', 
        r'.card {\n            background-color: var(--bg-panel);\n            border: 1px solid var(--border);\n            border-radius: 8px;\n            padding: 12px;\n            box-shadow: 0 2px 4px rgba(0,0,0,0.1);', html
    )
    html = html.replace('padding: 20px;\n            font-size: 1.25rem;', 'padding: 16px;\n            font-size: 1.1rem;')
    html = html.replace('padding: 12px 24px;\n            color: var(--text-secondary);', 'padding: 10px 16px;\n            color: var(--text-secondary);')

    # 4. Stat Values
    html = re.sub(
        r'font-size: 2\.5rem;\s*font-weight: 700;\s*color: var\(--text-primary\);\s*margin-bottom: 8px;', 
        r'font-size: 1.8rem;\n            font-weight: 700;\n            color: var(--text-primary);\n            margin-bottom: 4px;', html
    )
    html = html.replace('font-size: 1.4rem;', 'font-size: 1.2rem;')

    # 5. Chart heights & Bar widths (barPercentage: 0.3 for live chart)
    html = html.replace("backgroundColor: '#3b82f6' }]", "backgroundColor: '#3b82f6', barPercentage: 0.3, categoryPercentage: 0.6 }]")
    
    html = html.replace('style="max-height: 250px;"', 'style="max-height: 180px;"')
    html = html.replace('height: 150px; margin-bottom: 24px;', 'height: 120px; margin-bottom: 12px;')
    
    # searchChart container
    html = re.sub(
        r'<div style="height: 300px;">\s*<canvas id="searchChart"></canvas>\s*</div>',
        r'<div style="height: 200px;">\n                            <canvas id="searchChart" style="max-height: 200px;"></canvas>\n                        </div>', html
    )
    
    # perfChart container
    html = re.sub(
        r'<div style="height: 200px;">\s*<canvas id="perfChart"></canvas>\s*</div>',
        r'<div style="height: 160px;">\n                                <canvas id="perfChart" style="max-height: 160px;"></canvas>\n                            </div>', html
    )

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)
    print("UI Overhaul complete.")

if __name__ == "__main__":
    patch_file()
