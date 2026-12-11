import sys, threading, json, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import server
from playwright.sync_api import sync_playwright
httpd=server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
threading.Thread(target=httpd.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{httpd.server_port}'
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox']); page=b.new_page(viewport={'width':1450,'height':1000}); errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 page.set_content((server.ROOT/'index.html').read_text());page.select_option('#mode','mock');page.locator('.sample').first.click();page.wait_for_function("document.querySelector('#status').textContent.includes('Goal verified')",timeout=18000);assert 'last 30 days' in page.locator('main').inner_text();print('PASS auto report')
 page.locator('.sample').nth(1).click();page.wait_for_function("document.querySelector('#status').textContent.includes('Goal verified')",timeout=18000);assert 'Demo Construction' in page.locator('main').inner_text();print('PASS auto prospect')
 page.click('#reset');page.select_option('#execution','guided');page.locator('.sample').first.click();page.wait_for_selector('[data-guide="home-reports"].guide-target');page.click('[data-guide="home-reports"]');page.wait_for_selector('[data-guide="client-reports"].guide-target');page.click('[data-guide="client-reports"]');page.wait_for_selector('[data-guide="report-period"].guide-target');page.select_option('#report-period-input','30');page.wait_for_selector('[data-guide="generate-report"].guide-target');page.click('[data-guide="generate-report"]');page.wait_for_function("document.querySelector('#status').textContent.includes('Goal verified')");print('PASS guided')
 page.click('#reset');page.select_option('#execution','auto');page.fill('#query','Generate a client report');page.click('#send');page.wait_for_function("document.querySelector('#status').textContent.includes('Waiting for broker input')");page.fill('#query','90 days');page.click('#send');page.wait_for_function("document.querySelector('#status').textContent.includes('Goal verified')");assert 'last 90 days' in page.locator('main').inner_text();print('PASS ask/resume')
 page.click('#reset');page.select_option('#mode','live');page.evaluate("window.fetch=async()=>({ok:true,json:async()=>({decision:{goal:'report',action:'click',target_id:'bad',value:'',message:'bad'},usage:{}})})");page.locator('.sample').first.click();page.wait_for_function("document.querySelector('#status').textContent.includes('Stopped safely')");assert 'Dashboard' in page.locator('main').inner_text();print('PASS invalid live target rejected')
 assert not errs,errs
 b.close()
httpd.shutdown()
