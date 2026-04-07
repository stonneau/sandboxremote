import mujoco
import numpy as np

# Minimal XML model for a Mujoco simulation
MODEL_XML = """
<mujoco>
    <worldbody>
        <body name='box' pos='0 0 0.1'>
            <geom type='box' size='0.1 0.1 0.1'/>
        </body>
    </worldbody>
</mujoco>
"""

def main():
    # Load the model from the XML string
    model = mujoco.MjModel.from_xml_string(MODEL_XML)
    data = mujoco.MjData(model)
    print("Hello, Mujoco!")
    print(f"Model has {model.nbody} bodies.")
    # Try to display the simulation if mujoco.viewer is available
    try:
        import mujoco.viewer as mj_viewer
        with mj_viewer.launch_passive(model, data) as viewer:
            print("Mujoco viewer launched. Close the window to exit.")
            running = True
            while running:
                mujoco.mj_step(model, data)
                viewer.sync()
                # The viewer will close when the user closes the window
                running = viewer.is_running()
    except ImportError:
        print("mujoco.viewer is not available. Stepping simulation without display.")
        for i in range(5):
            mujoco.mj_step(model, data)
            print(f"Step {i+1}: time = {data.time}")

if __name__ == "__main__":
    main()
