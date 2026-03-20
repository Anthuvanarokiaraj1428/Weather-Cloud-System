import re

def patch_file():
    with open(r"c:\Users\Asus\cloud project\frontend\index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # Layout Spacing & Card Padding
    html = re.sub(r'grid-template-columns: repeat\(auto-fit, minmax\(300px, 1fr\)\);', 
                  r'grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));', html)
    html = re.sub(r'grid-template-columns: repeat\(auto-fit, minmax\(450px, 1fr\)\);', 
                  r'grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));', html)
    
    html = re.sub(r'\.mb-24 \{\s*margin-bottom: 24px;\s*\}', r'.mb-24 { margin-bottom: 16px; }', html)
    html = re.sub(r'\.mb-40 \{\s*margin-bottom: 40px;\s*\}', r'.mb-40 { margin-bottom: 24px; }', html)
    html = re.sub(r'\.card \{\s*background-color: var\(--bg-panel\);\s*border: 1px solid var\(--border\);\s*border-radius: 12px;\s*padding: 24px;', 
                  r'.card {\n            background-color: var(--bg-panel);\n            border: 1px solid var(--border);\n            border-radius: 8px;\n            padding: 16px;', html)
    
    # Architecture Diagram
    html = re.sub(r'\.arch-diagram \{\s*display: flex;', 
                  r'.arch-diagram {\n            display: flex;\n            gap: 10px;', html)
    html = re.sub(r'padding: 40px 20px;', r'padding: 20px 10px;', html)
    html = re.sub(r'padding: 16px 24px;\s*border-radius: 12px;', 
                  r'padding: 12px;\n            border-radius: 8px;\n            font-size: 0.85rem;', html)

    # Chart Heights & Maintain Aspect Ratio
    html = re.sub(r'height="200"', r'height="150" style="max-height: 150px;"', html)
    html = re.sub(r'height: 100px;', r'height: 150px;', html)
    html = re.sub(r'height: 300px;', r'height: 250px;', html)
    html = re.sub(r'height: 200px;', r'height: 200px;', html)

    # Performance Compare Cards alignment & font size
    html = re.sub(r'font-size: 2rem;', r'font-size: 1.4rem;', html)
    html = re.sub(r'padding: 20px;\s*text-align: center;', r'padding: 12px;\n            text-align: center;', html)
    
    # HTML Labels
    html = html.replace('Before (Raw DB)', 'Before Optimization')
    html = html.replace('After (Redis+Idx)', 'After Optimization')
    html = html.replace('Before</div>', 'Before Optimization</div>')
    html = html.replace('After</div>', 'After Optimization</div>')

    # Loading Experience (Skeleton / Text)
    js_load = '''function setBtnLoading(btnId, isLoading, defaultText) {
            const btn = document.getElementById(btnId);
            if (isLoading) {
                btn.disabled = true;
                btn.dataset.origin = btn.innerHTML;
                btn.innerHTML = `<span style="opacity:0.7">Fetching data...</span>`;
            } else {
                btn.disabled = false;
                btn.innerHTML = defaultText;
            }
        }'''
    html = re.sub(r'function setBtnLoading.*?}\n\s*}', js_load, html, flags=re.DOTALL)

    # Tooltip and Badges
    js_badge = '''function updateBadge(badgeId, cacheStatus) {
            const b = document.getElementById(badgeId);
            if(!b) return;
            b.title = "Cache improves response time significantly";
            if (cacheStatus === 'HIT') {
                b.className = 'badge cache';
                b.innerText = 'CACHE ⚡';
            } else {
                b.className = 'badge db';
                b.innerText = 'DATABASE 🗄️';
            }
            if (badgeId !== 'searchBadge' && typeof updateLiveChart === 'function') updateLiveChart();
        }'''
    html = re.sub(r'function updateBadge.*?}\n\s*}', js_badge, html, flags=re.DOTALL)

    # Error fallbacks internally inside try/catches
    html = re.sub(r'id="currTemp">--<span', r'id="currTemp">--<span', html) # Anchor
    html = html.replace("} catch (e) { }", "} catch (e) { console.error('Data error'); }")

    # Chart Bar Thickness (monChart)
    html = re.sub(r"type: 'bar',\s*data: { labels: \['Avg Temp'\], datasets: \[{ label: 'Temperature °C', data: \[0\], backgroundColor: '#10b981' \]} \],", 
                  r"type: 'bar', data: { labels: ['Avg Temp'], datasets: [{ label: 'Temperature °C', data: [0], backgroundColor: '#10b981', barPercentage: 0.4 }] },", html)
    
    # Live data hooks for Performance
    perf_js = '''
        async function fetchRealMetrics() {
            try {
                const res = await fetch(`${API_URL}/metrics`);
                const data = await res.json();
                document.getElementById('dashCache').innerHTML = `${data.cache_hit_rate.toFixed(1)}<span class="stat-unit">%</span>`;
                if(window.pieChart) {
                    window.pieChart.data.datasets[0].data = [data.cache_hits, data.total_requests - data.cache_hits];
                    window.pieChart.update();
                }
            } catch(e) {}
            try {
                const res2 = await fetch(`${API_URL}/load-test-results`);
                const dt = await res2.json();
                document.querySelectorAll('.comp-val').forEach(el => {
                    if(el.innerHTML.includes('ms')) {
                        if(el.classList.contains('bad')) el.innerHTML = `${dt.latency_before}<span style="font-size:1rem;">ms</span>`;
                        if(el.classList.contains('good')) el.innerHTML = `${dt.latency_after}<span style="font-size:1rem;">ms</span>`;
                    }
                    if(el.innerHTML.includes('rps')) {
                        if(el.classList.contains('bad')) el.innerHTML = `${dt.rps_before}<span style="font-size:1rem;">rps</span>`;
                        if(el.classList.contains('good')) el.innerHTML = `${dt.rps_after}<span style="font-size:1rem;">rps</span>`;
                    }
                });
            } catch(e) {}
        }
    '''
    
    if "async function fetchRealMetrics" not in html:
        html = html.replace('async function checkHealth() {', perf_js + '\n        async function checkHealth() {')
    html = html.replace("checkHealth();", "checkHealth(); fetchRealMetrics();")
    html = html.replace("setInterval(checkHealth, 5000);", "setInterval(checkHealth, 5000); setInterval(fetchRealMetrics, 5000);")
    
    # Store pieChart correctly
    html = html.replace("new Chart(document.getElementById('cachePieChart')", "window.pieChart = new Chart(document.getElementById('cachePieChart')")

    # Add error rendering inside catch blocks for data fetches
    html = re.sub(r'catch \(e\) \{\s*console\.error\(\'Data error\'\);\s*\}', 
        r"""catch (e) { 
                const btn = document.querySelector('button[disabled]');
                if(btn) {
                    const card = btn.closest('.card');
                    if(card) {
                        const val = card.querySelector('.stat-value');
                        if(val) val.innerHTML = '<span style="font-size:1rem; color:var(--accent-danger);">Unable to fetch data</span>';
                    }
                }
            }""", html)

    # Re-write the file
    with open(r"c:\Users\Asus\cloud project\frontend\index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("UI Overhaul complete.")

if __name__ == "__main__":
    patch_file()
