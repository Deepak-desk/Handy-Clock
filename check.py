import os, tempfile, runpy, time
from PIL import ImageGrab
temp=tempfile.TemporaryDirectory()
os.environ['XDG_CONFIG_HOME']=temp.name
mod=runpy.run_path('handy',run_name='handy')
app=mod['Clock']()
app.sound=lambda:None
app.register()
app.activate()
def wait():
    end=time.time()+.45
    while time.time()<end:
        mod['GLib'].MainContext.default().iteration(False)
        time.sleep(.005)
wait()
img=ImageGrab.grab(xdisplay=os.environ['DISPLAY'])
img.crop(img.getbbox()).save('preview.png')
for i in range(5):
    app.show_page(i)
    wait()
    if i==1:
        app.edit()
        dialog=app.win.list_toplevels()
        d=next(w for w in dialog if w.get_title()=='Alarm')
        d.get_child().get_last_child().emit('clicked')
        assert app.data['alarms'][0]['due']>time.time()
        app.remove('alarms',app.data['alarms'][0])
    if i==2:
        app.create('test',1)
        app.win.close()
        assert not app.win.get_visible()
        wait()
        wait()
        wait()
        assert app.alerts and app.win.get_visible()
        app.banner.get_last_child().emit('clicked')
    if i==4:
        app.create('test',1,[1,1,2,1,False])
        t=app.data['timers'][0]
        for _ in range(3):
            t['due']=time.time()-.1
            app.tick()
        assert not app.data['timers']
app.show_page(0)
app.plan()
app.toggle()
app.city()
wait()
print('Passed')
