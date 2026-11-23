# imports for script
import maya.cmds as cmds 
import math


def radius_generation(radius_value,nmb_objects,size_objets,repetition_value,distance_value):


    
    selection = cmds.ls(selection=True)

    target_object = selection[0]

    cmds.undoInfo(openChunk=True, chunkName="Generation")

    try: 

        if cmds.objExists("circle_group"):
                cmds.delete("circle_group")
        
        center = cmds.xform(target_object,query=True,worldSpace=True,translation=True)
        
        group = cmds.group(empty=True, name="circle_group")
        
        for i in range(repetition_value):
        
            for j in range(nmb_objects):
                
                    angle = (2 * math.pi / nmb_objects) * j
                
                    x = center[0] + math.cos(angle) * (radius_value)
                    z = center[2] + math.sin(angle) * (radius_value)
                
                    cube = cmds.polyCube(name="circle_Cube_#",width=size_objets,height=size_objets,depth=size_objets)[0]

                    if i == 0: 
                          cmds.xform(cube,worldSpace=True,translation=(x,center[1],z))

                    else:
                          cmds.xform(cube,worldSpace=True,translation=(x, center[1] + (distance_value * i) , z))
                          
                          
                    rotation_y = -math.degrees(angle) - 90

                    cmds.rotate(0,rotation_y,0,cube,relative=True)
                
                    cmds.parent(cube,group)

        cmds.select(target_object, replace=True)

        
    finally: 
          cmds.undoInfo(closeChunk=True)
         
    
    


    
        


    







