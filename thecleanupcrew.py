import maya.cmds as cmds
from PySide6 import QtWidgets


def renameObjects(newName, autoNumber):

    selectedObjects = cmds.ls(selection=True)

    for i, obj in enumerate(selectedObjects):

        if autoNumber:
            cmds.rename(obj, f"{newName}_{i + 1:02d}")
        else:
            cmds.rename(obj, newName)


def deleteHistory():

    selectedObjects = cmds.ls(selection=True)

    cmds.delete(selectedObjects, constructionHistory=True)


def freezeTransforms():

    selectedObjects = cmds.ls(selection=True)

    cmds.makeIdentity(selectedObjects, apply=True, translate=True, rotate=True,
                      scale=True)


def centerPivot():

    selectedObjects = cmds.ls(selection=True)

    for obj in selectedObjects:
        cmds.xform(obj, centerPivots=True)


def groupObjects():

    selectedObjects = cmds.ls(selection=True)

    if selectedObjects:
        cmds.group(selectedObjects, name="Grouped_Objects")


class CleanupCrewGUI (QtWidgets.QWidget):

    def __init__(self):
        super(CleanupCrewGUI, self).__init__()

        self.setWindowTitle("The Cleanup Crew 🧹")
        self. setFixedSize(350, 350)

        self.createWidgets()

    def createWidgets(self):

        layout = QtWidgets.QVBoxLayout()

        # Rename
        self.nameLabel = QtWidgets.QLabel("New Object Name")
        self.nameField = QtWidgets.QLineEdit()

        self.numberCheckBox = QtWidgets.QCheckBox("Automatic Numbering")

        self.renameButton = QtWidgets.QPushButton("Rename Selected")

        # Cleanup
        self.deleteHistoryButton = QtWidgets.QPushButton("Delete History")

        self.freezeButton = QtWidgets.QPushButton("Freeze Transforms")

        self.centerPivotButton = QtWidgets.QPushButton("Center Pivot")

        # Organization
        self.findUnnamedButton = QtWidgets.QPushButton("Find Default Names")

        self.groupButton = QtWidgets.QPushButton("Group Objects")

        # Widgets
        layout.addWidget(self.nameLabel)
        layout.addWidget(self.nameField)

        layout.addWidget(self.numberCheckBox)

        layout.addWidget(self.renameButton)

        layout.addWidget(self.deleteHistoryButton)

        layout.addWidget(self.freezeButton)

        layout.addWidget(self.centerPivotButton)

        layout.addWidget(self.findUnnamedButton)

        layout.addWidget(self.groupButton)

        self.setLayout(layout)

        self.renameButton.clicked.connect(self.renameSelected)
        self.deleteHistoryButton.clicked.connect(self.deleteHistory)
        self.freezeButton.clicked.connect(self.freezeTransforms)
        self.centerPivotButton.clicked.connect(self.centerPivot)
        self.groupButton.clicked.connect(self.groupObjects)

    def renameSelected(self):

        newName = self.nameField.text()
        autoNumber = self.numberCheckBox.isChecked()
        renameObjects(newName, autoNumber)

    def deleteHistory(self):

        deleteHistory()

    def freezeTransforms(self):

        freezeTransforms()

    def centerPivot(self):

        centerPivot()

    def groupObjects(self):

        groupObjects()


window = CleanupCrewGUI()
window.show()
