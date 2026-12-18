import os,tempfile,runpy,json,time
from pathlib import Path
from PIL import ImageGrab
tmp=tempfile.TemporaryDirectory()
os.environ['XDG_CONFIG_HOME']=tmp.name
mod=runpy.run_path('widget',run_name='widget')
Gtk=mod['Gtk']
app=mod['app']
app.register()
app.activate()
def wait():
    end=time.monotonic()+.55
    while time.monotonic()<end:
        mod['GLib'].MainContext.default().iteration(False)
        time.sleep(.005)
def children(w):
    child=w.get_first_child()
    while child:
        yield child
        yield from children(child)
        child=child.get_next_sibling()
def find(w,kind):
    return next(c for c in children(w) if isinstance(c,kind))
def open_panel():
    menu=find(win,Gtk.MenuButton)
    menu.popup()
    wait()
    find(menu.get_popover(),Gtk.Button).emit('clicked')
    wait()
    return next(w for w in Gtk.Window.list_toplevels() if w.get_title()=='Customize widget')
wait()
win=app.get_active_window()
win.set_default_size(510,280)
wait()
panel=open_panel()
find(panel,Gtk.Scale).set_value(45)
font=find(panel,Gtk.FontDialogButton)
font.set_font_desc(mod['Pango'].FontDescription.from_string('DejaVu Serif Bold 32'))
rgba=mod['Gdk'].RGBA()
rgba.parse('#ffcb70')
find(panel,Gtk.ColorDialogButton).set_rgba(rgba)
find(panel,Gtk.CheckButton).set_active(True)
panel.close()
wait()
prefs=Path(tmp.name)/'handy-clock/widget.json'
style=json.loads(prefs.read_text())
print(style)
assert style['width']==510 and style['height']==280 and style['opacity']==45 and style['seconds']
assert 'Serif' in style['font'] and style['color']=='rgb(255,203,112)'
win.close()
app.activate()
wait()
win=app.get_active_window()
assert win.get_width()==510 and abs(find(win,Gtk.DrawingArea).get_opacity()-.45)<.01
img=ImageGrab.grab(xdisplay=os.environ['DISPLAY'])
img.crop(img.getbbox()).save('widget-custom.png')
panel=open_panel()
next(c for c in children(panel) if isinstance(c,Gtk.Button) and c.get_label()=='Reset appearance').emit('clicked')
wait()
style=json.loads(prefs.read_text())
print(style)
assert style['width']==374 and style['opacity']==100 and style['color']=='white'
print('Appearance passed')
