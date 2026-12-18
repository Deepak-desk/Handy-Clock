import tempfile,subprocess,os,json,time
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    os.environ['XDG_CONFIG_HOME']=tmp
    state=Path(tmp)/'handy-clock/state.json'
    p=subprocess.Popen(['./handy','watch'])
    try:
        for i in range(50):
            if state.exists(): break
            time.sleep(.1)
        assert json.loads(state.read_text())['watch']['start'] is not None
        for arg in ['watch','5','reset','stopwatch']:
            subprocess.run(['./handy',arg],timeout=5,check=True)
            data=json.loads(state.read_text())
            if arg=='watch': assert data['watch']['start'] is None and data['watch']['elapsed']>0
            if arg=='5': assert len(data['timers'])==1 and data['timers'][0]['left']==300
            if arg=='reset': assert data['watch']['elapsed']==0
        tid=data['timers'][0]['id']
        subprocess.run(['./handy','10'],check=True)
        other=json.loads(state.read_text())['timers'][1]
        for action in ['pause','reset','resume','stop']:
            subprocess.run(['./handy','timer-'+action,tid],check=True,timeout=5)
            timers=json.loads(state.read_text())['timers']
            assert timers[-1]==other
            if action=='pause': assert timers[0]['due'] is None and timers[0]['left']<300
            if action=='reset': assert timers[0]['due'] is None and timers[0]['left']==300
            if action=='resume': assert timers[0]['due']>time.time()+298
            if action=='stop': assert timers==[other]
        print('Quick actions passed')
    finally:
        p.terminate()
        p.wait()
