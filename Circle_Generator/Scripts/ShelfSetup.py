from maya import cmds 

def _init_circle_generator():
    from Circle_Generator import Shelf
    Shelf.create_shelf()


if not cmds.about(batch=True):
    cmds.evalDeferred(_init_circle_generator)
    

