def load_plugin():
    from thonny import get_workbench
    from .panel import open_panel

    workbench = get_workbench()
    workbench.add_command("stereo_create", "tools", "Создать стереоизображение",
                          lambda: open_panel(workbench))
