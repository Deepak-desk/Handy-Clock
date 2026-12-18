import os,subprocess,time,tempfile,json
from pathlib import Path
from PIL import ImageGrab
with tempfile.TemporaryDirectory() as tmp:
    os.environ['XDG_CONFIG_HOME']=tmp
    os.environ['HANDY_TEST']='1'
    path=Path(tmp)/'handy-clock'
    path.mkdir()
    (path/'state.json').write_text(json.dumps(dict(military=False,cities=[],alarms=[],timers=[dict(name='Focus 1 of 4',due=time.time()+1500)])))
    p=subprocess.Popen(['./widget'])
    try:
        time.sleep(1)
        assert p.poll() is None
        flags=subprocess.check_output(["xprop","-name","Handy Clock Widget","_NET_WM_STATE"],text=True)
        print(flags)
        assert "_NET_WM_STATE_SKIP_TASKBAR" in flags and "_NET_WM_STATE_SKIP_PAGER" in flags
        img=ImageGrab.grab(xdisplay=os.environ['DISPLAY'])
        img.crop(img.getbbox()).save('widget.png')
    finally:
        p.terminate()
        p.wait()
    for theme in ['Ocean','Glass',str(Path('widget.png').resolve())]:
        (path/'background.json').write_text(json.dumps(theme))
        p=subprocess.Popen(['./widget'],stderr=subprocess.PIPE)
        try:
            time.sleep(.8)
            assert p.poll() is None
            capture=ImageGrab.grab(xdisplay=os.environ['DISPLAY'])
            assert capture.getbbox() and capture.tobytes()!=img.tobytes()
        finally:
            p.terminate()
            errors=p.communicate()[1]
            assert b'Traceback' not in errors,errors
    print('Backgrounds passed')
