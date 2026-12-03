from PySide6.QtWidgets import (QWidget, QPushButton, 
                               QVBoxLayout, QHBoxLayout, 
                               QLabel,QDoubleSpinBox,QGroupBox,
                               QSpinBox,QCheckBox)
from PySide6.QtCore import Qt
import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance

def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer),QWidget)


import importlib
import Functions
importlib.reload(Functions)

class RadiusGenerator(QWidget):

    # defining the construction function 
    def __init__(self):
        super().__init__(maya_main_window())
        self.setWindowFlag(Qt.Window)
        self.setWindowTitle("Radius Geometry Generator")
        self.setFixedWidth(500)
        self.setFixedHeight(700)
        self.build_ui()


    #function that construction the window for gathering all the values
    def build_ui(self):

        # creating the main layout
        main_layout = QVBoxLayout(self)

        # ------------ RADIUS FROM POINTS -------------

        # creating the group and giving it its layouts 
        radius_value_group = QGroupBox("Radius From Center")
        radius_value_layout = QHBoxLayout(self)
        radius_value_group.setLayout(radius_value_layout)

        # creating all the value gathering widgets and connecting them to the function 
        radius_value_label = QLabel("Radius (cm) :")
        self.radius_value = QDoubleSpinBox()
        self.radius_value.setValue(5)
        self.radius_value.setRange(1,999)
        self.radius_value.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))

        # adding all widgets to the layouts of the group 
        radius_value_layout.addWidget(radius_value_label)
        radius_value_layout.addWidget(self.radius_value)
 

        # ------------ NUMBER OF OBJECTS  -------------
        
        # creating the group and giving it its layouts 
        nmb_obj_group = QGroupBox("Number Of Objects In Circumference")
        nmb_obj_layout = QHBoxLayout(self)
        nmb_obj_group.setLayout(nmb_obj_layout)

        # creating all the value gathering widgets and connecting them to the function 
        nmb_obj_label = QLabel("Number :")
        self.nmb_obj_value = QSpinBox()
        self.nmb_obj_value.setValue(10)
        self.nmb_obj_value.setRange(1,360)
        self.nmb_obj_value.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))

        # adding all widgets to the layouts of the group 
        nmb_obj_layout.addWidget(nmb_obj_label)
        nmb_obj_layout.addWidget(self.nmb_obj_value)

        # ------------ OBJECT SIZE -------------

        # creating the group and giving it its layouts 
        size_obj_group = QGroupBox("Size Of The Objects (cm³)")
        size_obj_layout = QHBoxLayout(self)
        size_obj_group.setLayout(size_obj_layout)

        # creating all the value gathering widgets and connecting them to the function  
        size_obj_label_x = QLabel("Size X :")
        self.size_obj_value_x= QDoubleSpinBox()
        self.size_obj_value_x.setValue(1)
        self.size_obj_value_x.setRange(0,999)
        self.size_obj_value_x.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))
        size_obj_label_y = QLabel("Size Y :")
        self.size_obj_value_y = QDoubleSpinBox()
        self.size_obj_value_y.setValue(1)
        self.size_obj_value_y.setRange(0,999)
        self.size_obj_value_y.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))
        size_obj_label_z = QLabel("Size Z :")
        self.size_obj_value_z = QDoubleSpinBox()
        self.size_obj_value_z.setValue(1)
        self.size_obj_value_z.setRange(0,999)
        self.size_obj_value_z.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))
        # adding all widgets to the layouts of the group 
        size_obj_layout.addWidget(size_obj_label_x)
        size_obj_layout.addWidget(self.size_obj_value_x)
        size_obj_layout.addWidget(size_obj_label_y)
        size_obj_layout.addWidget(self.size_obj_value_y)
        size_obj_layout.addWidget(size_obj_label_z)
        size_obj_layout.addWidget(self.size_obj_value_z)

        # ------------ OBJECT ROTATION -------------
        
        # creating the group and giving it its layouts 
        rot_obj_group = QGroupBox("Rotation Of The Objects (degrees)")
        rot_obj_layout = QHBoxLayout(self)
        rot_obj_group.setLayout(rot_obj_layout)
        
        # creating all the value gathering widgets and connecting them to the function  
        rot_obj_label_x = QLabel("Angle X :")
        self.rot_obj_value_x= QDoubleSpinBox()
        self.rot_obj_value_x.setValue(1)
        self.rot_obj_value_x.setRange(-360,360)
        self.rot_obj_value_x.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))
        rot_obj_label_y = QLabel("Angle Y :")
        self.rot_obj_value_y = QDoubleSpinBox()
        self.rot_obj_value_y.setValue(1)
        self.rot_obj_value_y.setRange(-360,360)
        self.rot_obj_value_y.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))
        rot_obj_label_z = QLabel("Angle Z :")
        self.rot_obj_value_z = QDoubleSpinBox()
        self.rot_obj_value_z.setValue(1)
        self.rot_obj_value_z.setRange(-360,360)
        self.rot_obj_value_z.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))
        
        # adding all widgets to the layouts of the group 
        rot_obj_layout.addWidget(rot_obj_label_x)
        rot_obj_layout.addWidget(self.rot_obj_value_x)
        rot_obj_layout.addWidget(rot_obj_label_y)
        rot_obj_layout.addWidget(self.rot_obj_value_y)
        rot_obj_layout.addWidget(rot_obj_label_z)
        rot_obj_layout.addWidget(self.rot_obj_value_z)


        # ------------ NUMBER OF REPETITION -------------

        # creating the group and giving it its layouts 
        repetition_value_group = QGroupBox("Number Of Repetitions")
        repetition_value_layout = QHBoxLayout(self)
        repetition_value_group.setLayout(repetition_value_layout)

        # creating all the value gathering widgets and connecting them to the function 
        repetition_value_label = QLabel("Repetitions :")
        self.repetition_value = QSpinBox()
        self.repetition_value.setValue(1)
        self.repetition_value.setRange(1,999)
        self.repetition_value.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))

        # adding all widgets to the layouts of the group 
        repetition_value_layout.addWidget(repetition_value_label)
        repetition_value_layout.addWidget(self.repetition_value)


        # ------------ DISTANCE BETWEEN REPETITIONS -------------

        # creating the group and giving it its layouts 
        distance_value_group = QGroupBox("Distance Between Repetitions")
        distance_value_layout = QHBoxLayout(self)
        distance_value_group.setLayout(distance_value_layout)

        # creating all the value gathering widgets and connecting them to the function 
        distance_value_label = QLabel("Distance (cm) :")
        self.distance_value = QDoubleSpinBox()
        self.distance_value.setValue(2)
        self.distance_value.setRange(1,999)
        self.distance_value.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))

        # adding all widgets to the layouts of the group 
        distance_value_layout.addWidget(distance_value_label)
        distance_value_layout.addWidget(self.distance_value)

        # ------------ VERTICAL OFFSET ------------- 

        # creating the group and giving it its layouts 
        offset_value_group = QGroupBox("Vertical Offset")
        offset_value_layout = QHBoxLayout(self)
        offset_value_group.setLayout(offset_value_layout)

        # creating all the value gathering widgets and connecting them to the function 
        offset_value_label = QLabel("Offset :")
        self.offset_value = QDoubleSpinBox()
        self.offset_value.setValue(0)
        self.offset_value.setRange(0,999)
        self.offset_value.valueChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))

        # adding all widgets to the layouts of the group 
        offset_value_layout.addWidget(offset_value_label)
        offset_value_layout.addWidget(self.offset_value)


        # ------------ ARE OBJECTS FACING THE CENTER -------------

        # creating the group and giving it its layout
        facing_orientation_group = QGroupBox("Are Objects Facing The Center ")
        facing_orientation_layout = QHBoxLayout(self)
        facing_orientation_group.setLayout(facing_orientation_layout)

        # creating the value and connecting its changes to the function 
        orientation_value = QCheckBox("Is Facing Center")
        orientation_value.stateChanged.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),False,self))

        # adding all widgets to the layouts of the group 
        facing_orientation_layout.addWidget(orientation_value)

        # ------------ BUTTONS -------------

        # creating the reset button
        reset_button = QPushButton("Reset To Default")

        # connect the button to the reset function (the lambda prevent the script from calling the function immediately)
        reset_button.clicked.connect(self.reset)

        # creating the apply button
        apply_button = QPushButton("Apply")

        # connect the button to the generate function (the lambda prevent the script from calling the function immediately)
        apply_button.clicked.connect(lambda: Functions.radius_generation(self.radius_value.value(),self.nmb_obj_value.value(),
                                                                                  self.size_obj_value_x.value(),self.size_obj_value_y.value(),
                                                                                  self.size_obj_value_z.value(),self.rot_obj_value_x.value(),
                                                                                  self.rot_obj_value_y.value(),self.rot_obj_value_z.value(),
                                                                                  self.repetition_value.value(),self.distance_value.value(),
                                                                                  orientation_value.isChecked(),self.offset_value.value(),True,self))

        
        # add all groups to the main layout 
        main_layout.addWidget(radius_value_group)
        main_layout.addWidget(nmb_obj_group)
        main_layout.addWidget(size_obj_group)
        main_layout.addWidget(rot_obj_group)
        main_layout.addWidget(repetition_value_group)
        main_layout.addWidget(distance_value_group)
        main_layout.addWidget(offset_value_group)
        main_layout.addWidget(facing_orientation_group)
        main_layout.addWidget(reset_button)
        main_layout.addWidget(apply_button)


    # Function that reset all the variable to there original values 
    def reset(self):
        self.radius_value.setValue(5)
        self.nmb_obj_value.setValue(10)
        self.size_obj_value_x.setValue(1)
        self.size_obj_value_y.setValue(1)
        self.size_obj_value_z.setValue(1)
        self.rot_obj_value_x.setValue(1)
        self.rot_obj_value_y.setValue(1)
        self.rot_obj_value_z.setValue(1)
        self.repetition_value.setValue(1)
        self.distance_value.setValue(2)
        self.offset_value.setValue(0)



        