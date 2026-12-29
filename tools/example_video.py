"""전투 장면을 60fps 영상으로 찍는 본보기. bash tools/run.sh tools/example_video.py
시계를 멈추고 한 프레임씩 찍어서, 느린 컴퓨터에서도 실제 속도 그대로 나온다. 결과: /tmp/example.mp4"""
import asyncio,subprocess
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':392,'height':760},device_scale_factor=2); er=[]
        pg.on('pageerror',lambda e:er.append(str(e)[:300])); X=lambda s:pg.evaluate("s=>__x(s)",s)          # __x = 게임 안 코드 실행
        await pg.goto('http://localhost:8777/t_cl.html'); await pg.wait_for_timeout(1200); await pg.mouse.click(195,660); await pg.wait_for_timeout(900)
        await X("storyRun=()=>false; tutRun=()=>{}; saveChar=()=>{}; me=newChar('war','x'); me.lvl=20; stageClear=99; selStage=0; resetWorld(); startStage(); 1")
        await X("{ const u=updateMobs; updateMobs=dt=>{ G.timer=9; me.god=9; u(dt); G.mobs.forEach(m=>{ m.hp=1e9; m.atk=0; m.cd=9; }); }; } for(let i=0;i<3;i++)spawnMob(0,me.x+45+i*20,me.y-20+i*20,false); 1")
        await pg.wait_for_timeout(1500); await pg.clock.install(); await pg.clock.pause_at(await pg.evaluate('Date.now()+80'))
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','60','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','/tmp/example.mp4'],stdin=subprocess.PIPE)
        for i in range(120): await pg.clock.run_for(17 if i%3 else 16); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); ff.wait(); print('오류:',er); await b.close()
asyncio.run(main())
