# imports for script
from PySide6.QtWidgets import QApplication, QMessageBox
import maya.cmds as cmds 
import math


# function that generates the circle of objects and updates it 
def radius_generation(radius_value,nmb_objects,size_objets_x,size_objects_y,size_objects_z,
                      rot_objects_x,rot_objects_y,rot_objects_z,repetition_value,distance_value,
                      is_orientation_to_center,offset_value,is_applied,window):


    # gather all selected elements in the scene 
    selection = cmds.ls(selection=True)

    # return an error message if nothing is selected when the function is called
    if len(selection) == 0:
         message = QMessageBox()
         message.setIcon(QMessageBox.Icon.Critical)
         message.setWindowTitle("Error : No Object Selected")
         message.setText("Please Select an Object Before Modifing Parameters")
         message.setStandardButtons(QMessageBox.StandardButton.Ok)
         message.exec()

         return

    # define the target object if only one element is selected 
    if len(selection) == 1:
         target_object = selection[0]

    # define the target and the copy objecty if two elements are selected 
    elif len(selection) == 2: 
         target_object = selection[0]
         copy_object = selection[1]

    # create a chunk for the CTRL+Z functionality 
    cmds.undoInfo(openChunk=True, chunkName="Generation")

    # begining of the chunk 
    try: 

        # delete the old group to make a new visualiser 
        if cmds.objExists("circle_group_visualizer"):
                cmds.delete("circle_group_visualizer")

        # create a different non-visualizer group if the apply button is pressed 
        if is_applied == True:

            group = cmds.group(empty=True, name="circle_group")

        # create a regular visualizer group is any parameters are modified 
        else: 

            visualizer = cmds.group(empty=True, name="circle_group_visualizer")

        # gather the coodinates of the center of the target object 
        center = cmds.xform(target_object,query=True,worldSpace=True,translation=True)

        # for loop on the number of repetitions of circles 
        for i in range(repetition_value):

            # for loop on the number of objects created in the circle 
            for j in range(nmb_objects):

                    # calculate the angle of the object created in the circle 
                    angle = (2 * math.pi / nmb_objects) * j

                    # calculate the x and z positions of the object base on the angle 
                    x = center[0] + math.cos(angle) * (radius_value)
                    z = center[2] + math.sin(angle) * (radius_value)

                    # --------------- DEFAULT GENERATION ---------------------
                     
                    # generation if only the target is selected (generates default cubes)
                    if len(selection) == 1:

                        # create the default cube 
                        cube = cmds.polyCube(name="circle_Cube_#",width=size_objets_x,height=size_objects_y,depth=size_objects_z)[0]

                        # place and rotate the cube around the target for the first repetition 
                        if i == 0: 
                            cmds.xform(cube,worldSpace=True,translation=(x,center[1] + (offset_value * (j/10)),z))
                            cmds.rotate(rot_objects_x,rot_objects_y,rot_objects_z,cube,relative=True)

                        # place the cube around the target for all other repetitions 
                        else:
                            cmds.xform(cube,worldSpace=True,translation=(x, center[1] + (distance_value * i) + (offset_value * (j/10)), z))
                            cmds.rotate(rot_objects_x,rot_objects_y,rot_objects_z,cube,relative=True)

                        # make the cubes face the target if selected 
                        if is_orientation_to_center == True:

                          # calculate the rotation angle 
                          rotation_y = -math.degrees(angle) - 90

                          # apply the rotation 
                          cmds.rotate(0,rotation_y,0,cube,relative=True)

                        # put the cube in the applied group if selected 
                        if is_applied == True:
                            cmds.parent(cube,group)

                        # put the cubes in the visualizer group 
                        else:
                            cmds.parent(cube,visualizer)


                    # ------------------ COPY GENERATION ---------------------

                    # generations if the target and the copy are selected (the copy will be generated around the target)
                    if len(selection) == 2:

                         # copy the copy object 
                         copy = cmds.duplicate(copy_object,name="circle_Copy_#")

                         # scale the copy accordingly 
                         cmds.scale(size_objets_x,size_objects_y,size_objects_z,copy)

                         # place and rotate the copy around the target for the first repetition 
                         if i == 0: 
                             cmds.xform(copy,worldSpace=True,translation=(x,center[1] + (offset_value * (j/10)),z))
                             cmds.rotate(rot_objects_x,rot_objects_y,rot_objects_z,copy,relative=True)

                         # place and rotate the copy around the target for all other repetitions 
                         else:
                             cmds.xform(copy,worldSpace=True,translation=(x, center[1] + (distance_value * i) + (offset_value * (j/10)), z))
                             cmds.rotate(rot_objects_x,rot_objects_y,rot_objects_z,copy,relative=True)

                        # make the copies face the target if selected 
                         if is_orientation_to_center == True:

                           # calculate the rotation angle         
                           rotation_y = -math.degrees(angle) - 90

                           # apply the rotation 
                           cmds.rotate(0,rotation_y,0,copy,relative=True)

                         # put the copies in the applied group if selected
                         if is_applied == True:
                            cmds.parent(copy,group)

                         # put the copies in the visualizer group 
                         else:
                            cmds.parent(copy,visualizer)

        # close the window is apply was selected 
        if is_applied == True:
            window.close()

        # keep the selection on the target and the copy depending on what was selected before the generation 
        else:
            if len(selection) == 1:
               cmds.select(target_object, replace=True)

            elif len(selection) == 2: 
               cmds.select(target_object,copy_object,replace=True)

    # end of the chunk 
    finally: 
          cmds.undoInfo(closeChunk=True)
         
    
   
        


    







