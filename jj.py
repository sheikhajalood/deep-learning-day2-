from roboflow import Roboflow
rf = Roboflow(api_key="Ug7oaOrxjbIg9ZKDn35B")
project = rf.workspace("s-workspace-vcmmg").project("cat-dog-dog-cat")
version = project.version(1)
dataset = version.download("yolov8")
                
                