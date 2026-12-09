import pybullet as p
import time
import pybullet_data
physicsClient = p.connect(p.GUI)#or p.DIRECT for non-graphical version
p.setAdditionalSearchPath(pybullet_data.getDataPath()) #optionally
p.setGravity(0,0,-10)
planeId = p.loadURDF("plane.urdf")
cubeStartPos = [0,0,0]
cubeStartOrientation = p.getQuaternionFromEuler([0,0,0])
robot = p.loadURDF("Spyder.urdf",cubeStartPos, cubeStartOrientation, 
                   # useMaximalCoordinates=1, ## New feature in Pybullet
                   flags=p.URDF_USE_INERTIA_FROM_FILE)

def main():
    joint_id = 4
    #p.setJointMotorControl2(
    #   robot, joint_id, p.POSITION_CONTROL, targetPosition=0.0, force=0.3
    #)
    num_of_joints = p.getNumJoints(robot)
    for i in range(num_of_joints):
        print(p.getJointInfo(robot, i))


    for i in range (1000000000):
        p.stepSimulation()
        time.sleep(1./240.)
        
    p.disconnect()


if __name__ == '__main__':
    main()
