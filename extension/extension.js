import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import GLib from 'gi://GLib';
import Meta from 'gi://Meta';

const dir = GLib.build_filenamev([GLib.get_user_config_dir(), 'handy-clock']);
const file = GLib.build_filenamev([dir, 'position.json']);

export default class HandyDesktop extends Extension {
    enable() {
        this.widgets = new Set();
        this.mapId = global.window_manager.connect('map', (_, actor) =>
            this.track(actor.meta_window));
        this.grabId = global.display.connect('grab-op-end', (_, win) => {
            if (!this.widgets.has(win))
                return;
            const {x, y} = win.get_frame_rect();
            GLib.mkdir_with_parents(dir, 0o700);
            GLib.file_set_contents(file, JSON.stringify({x, y}));
        });
        for (const actor of global.get_window_actors())
            this.track(actor.meta_window);
    }

    track(win) {
        if (!win || win.get_transient_for() || win.get_window_type() !== Meta.WindowType.NORMAL ||
            win.get_gtk_application_id() !== 'io.handy.Widget' || this.widgets.has(win))
            return;
        this.widgets.add(win);
        win.connectObject('raised', () => win.lower(),
            'unmanaged', () => this.widgets.delete(win), this);
        win.stick();
        win.lower();
        if (!GLib.file_test(file, GLib.FileTest.EXISTS))
            return;
        try {
            const [, bytes] = GLib.file_get_contents(file);
            const {x, y} = JSON.parse(new TextDecoder().decode(bytes));
            if (!Number.isInteger(x) || !Number.isInteger(y))
                return;
            const {width, height} = win.get_frame_rect();
            const workspace = global.workspace_manager.get_active_workspace();
            let area = workspace.get_work_area_for_monitor(Main.layoutManager.primaryIndex);
            for (let i = 0; i < Main.layoutManager.monitors.length; i++) {
                const a = workspace.get_work_area_for_monitor(i);
                if (x >= a.x && x < a.x + a.width && y >= a.y && y < a.y + a.height)
                    area = a;
            }
            win.move_frame(true,
                Math.max(area.x, Math.min(x, area.x + area.width - width)),
                Math.max(area.y, Math.min(y, area.y + area.height - height)));
        } catch (e) {
            console.warn('Handy Clock placement', e);
        }
    }

    disable() {
        global.window_manager.disconnect(this.mapId);
        global.display.disconnect(this.grabId);
        for (const win of this.widgets) {
            win.disconnectObject(this);
            win.unstick();
        }
        this.widgets.clear();
    }
}
