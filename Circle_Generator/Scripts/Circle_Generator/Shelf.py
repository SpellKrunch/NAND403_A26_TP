import maya.cmds as cmds
import maya.mel as mel 


def create_shelf():
    shelf_name = "Circle_Generator"
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(shelf_name, exsit=True):
        buttons = cmds.shelfLayout(shelf_name, query=True, childArray=True)
        for i  in buttons:
            cmds.deleteUI(i)

    else:
        cmds.shelfLayout(shelf_name, parent=top_shelf)

    cmds.shelfButton(
        parent=shelf_name,
        label="Circle Generator",
        annotations="Creates a Circle of Custom Geometry Around a Center Object",
        image1="Circle_Generator.png",
        imageOverlayLabel="Circle Generator",
        command="import Circle_Generator.main; Circle_Generator.main.show()",
        SourceType="python",
    )