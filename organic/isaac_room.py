"""The simulated room of organic/sim_room.py, drawn by Isaac Sim instead of MuJoCo (2026-12-04 19:25; Kris: "usemos
isaac sim" (a colleague works in it), "armemos y probamos ahora con el experimento en isaac sim";
docs/EXPERIMENT_ORIENTING.md).

Same room, same people, same voices and ears, from the same seed: everything of the world (who walks where, who talks,
the room's acoustics by pyroomacoustics, the labels read only to score) is SimRoom's own code; only the picture is
Isaac Sim's (RTX renderer, a camera on the head with the same 80-degree vertical field; lamps fixed to the room). A
head that lives in one can live in the other: set_head, step, sample, ears, people_from_head are the same.

Isaac Sim is one heavy application (6.5 GB of memory): it is started once (`start()`), holds ONE scene, and each new
IsaacRoom rearranges that scene (furniture, people) rather than making another. A room made with `ears_only=True`
never touches the scene (the control that gives a head another room's sound). No physics is stepped: the neck and the
eye are still the head's own simple plants; the robot as an articulated body comes later.

Runs in Isaac Sim's Python (~/isaac-sim/venv), with NVIDIA's licence accepted (Kris, 2026-12-04 18:40):

    from organic.isaac_room import start, IsaacRoom
    start()                              # before anything else of Isaac Sim is imported
    room = IsaacRoom(seed=0)             # then as SimRoom

The GPU's temperature is read every few hundred pictures; above 85 C the room waits until it is under 75 C (Kris's
worry about long simulations; at full speed it measured 66 C).
"""
import os, subprocess, time
import numpy as np

from organic.sim_room import DT, HEAD, ROOM, SimRoom, _layout  # noqa: F401

_APP, _SC = None, None
TEX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "isaac_textures")


def start(headless=True):
    global _APP
    if _APP is None:
        os.environ.setdefault("OMNI_KIT_ACCEPT_EULA", "YES")
        from isaacsim import SimulationApp
        # (2026-12-04 19:33) every picture must be of its own moment. As installed, a picture was two renders late and
        # then went on changing for five more (anti-aliasing and denoisers that blend frames over time, an exposure
        # that adapts): the head would have been shown the past. Off: anything that carries one frame into the next
        # (and with it the effects no head here needs: Kris, "no necesitamos efectos especiales para nada").
        plain = [] if os.environ.get("ISAAC_PLAIN", "0") != "1" else [
            "--/rtx/post/aa/op=0", "--/rtx/post/histogram/enabled=false", "--/rtx/post/motionblur/enabled=false",
            "--/rtx/post/lensFlares/enabled=false", "--/rtx/post/dof/enabled=false", "--/rtx/reflections/enabled=false",
            "--/rtx/translucency/enabled=false", "--/rtx/ambientOcclusion/enabled=false", "--/rtx/indirectDiffuse/enabled=false",
            "--/rtx/directLighting/sampledLighting/enabled=false", "--/rtx/shadows/enabled=false", "--/app/asyncRendering=false",
            "--/rtx/raytracing/subsurface/enabled=false", "--/rtx/post/taa/enabled=false"]
        # (2026-12-04 20:10) The renderer that answers it: "RTX - Minimal" in its "textured diffuse" mode, lit by one
        # even ambient light (no rays gathered over frames, no indirect light, no effects). Read 20:07: with nothing
        # moving, consecutive pictures are IDENTICAL; after a 20-degree turn the first picture is the old view and the
        # second is exactly the settled one; 14 ms a render. (The default renderer, Real-Time 2.0, was two renders late
        # and noisy for a dozen more; the switches above did nothing to it and blacken this one, so they are off.)
        renderer = os.environ.get("ISAAC_RENDERER", "MinimalRendering")
        if renderer == "MinimalRendering":
            mode = os.environ.get("ISAAC_MINIMAL", "2")
            plain += [f"--/rtx/minimal/mode={mode}", f"--/rtx/sceneDb/ambientLightIntensity={os.environ.get('ISAAC_AMBIENT', '1.5')}"]
        plain = plain + os.environ.get("ISAAC_ARGS", "").split()
        cfg = {"headless": headless, "width": 264, "height": 144, "extra_args": plain, "renderer": renderer}
        if renderer == "MinimalRendering":
            cfg["minimal_shading_mode"] = int(mode)
        _APP = SimulationApp(cfg)
    return _APP


def _quat(yaw, pitch):
    """(w, x, y, z) of a camera looking along +x at yaw 0, turned yaw degrees about +z (to the left) and pitched up."""
    a, b = np.radians(yaw) / 2, np.radians(-pitch) / 2
    w1, z1, w2, y2 = np.cos(a), np.sin(a), np.cos(b), np.sin(b)
    return np.array([w1 * w2, -z1 * y2, w1 * y2, z1 * w2])


def _textures():
    """The room's surfaces as pictures on disk, as MuJoCo's built-in ones: flat colours with random marks, checkers."""
    from PIL import Image
    os.makedirs(TEX, exist_ok=True)
    rng = np.random.default_rng(1234)
    out = {}

    def marks(name, base, mark, share, n=256):
        p = os.path.join(TEX, name + ".png")
        if not os.path.exists(p):
            img = np.tile(np.array(base, np.float32), (n, n, 1))
            img[rng.random((n, n)) < share] = mark
            Image.fromarray((img * 255).astype(np.uint8)).save(p)
        out[name] = p

    def checker(name, a, b, n=256, k=8):
        p = os.path.join(TEX, name + ".png")
        if not os.path.exists(p):
            yy, xx = np.mgrid[0:n, 0:n] // (n // k)
            img = np.where(((yy + xx) % 2)[..., None] == 0, np.array(a, np.float32), np.array(b, np.float32))
            Image.fromarray((img * 255).astype(np.uint8)).save(p)
        out[name] = p
    for i, (c, m) in enumerate([((.62, .58, .52), (.25, .22, .2)), ((.5, .56, .6), (.2, .24, .28)), ((.6, .55, .5), (.3, .2, .15)), ((.55, .6, .52), (.22, .28, .2))]):
        marks(f"wall{i}", c, m, 0.2)
    checker("floor", (.45, .42, .38), (.35, .32, .3))
    checker("stuff0", (.5, .35, .2), (.3, .2, .1), n=64, k=4)
    marks("stuff1", (.3, .3, .45), (.8, .8, .8), 0.1, n=64)
    return out


def _scene(H, W, n_people=3):
    """The one scene: built the first time, reused after."""
    global _SC
    if _SC is not None:
        return _SC
    start()
    from isaacsim.core.api import World
    from isaacsim.core.api.materials import OmniPBR
    from isaacsim.core.api.objects import VisualCapsule, VisualCuboid, VisualSphere
    from isaacsim.sensors.camera import Camera
    import omni.usd
    from pxr import Gf, UsdLux
    world = World(stage_units_in_meters=1.0)
    stage = omni.usd.get_context().get_stage()
    tex = _textures()
    Wd, D, Hh = ROOM
    mats = {k: OmniPBR(prim_path=f"/World/Looks/{k}", name=k, texture_path=p, texture_scale=np.array([3.0, 2.0]) if k.startswith("wall") else np.array([6.0, 5.0]) if k == "floor" else np.array([2.0, 2.0]))
            for k, p in tex.items()}

    def box(name, pos, scale, mat=None, color=None):
        b = world.scene.add(VisualCuboid(prim_path=f"/World/{name}", name=name, position=np.array(pos, float), scale=np.array(scale, float),
                                         color=np.array(color if color is not None else (.7, .7, .68), float)))
        if mat is not None:
            b.apply_visual_material(mats[mat])
        return b
    box("floor", (Wd / 2, D / 2, -0.05), (Wd, D, 0.1), "floor")
    box("ceiling", (Wd / 2, D / 2, Hh + 0.05), (Wd, D, 0.1))
    for i, (pos, scale) in enumerate([((Wd / 2, -0.05, Hh / 2), (Wd, 0.1, Hh)), ((Wd / 2, D + 0.05, Hh / 2), (Wd, 0.1, Hh)),
                                      ((-0.05, D / 2, Hh / 2), (0.1, D, Hh)), ((Wd + 0.05, D / 2, Hh / 2), (0.1, D, Hh))]):
        box(f"wall{i}", pos, scale, f"wall{i}")
    furniture = [box(f"furniture{k}", (1, 1, 0.5), (0.5, 0.5, 1.0), f"stuff{k % 2}") for k in range(5)]
    tint = [((.8, .3, .2), (.9, .7, .6)), ((.2, .4, .8), (.8, .65, .5)), ((.3, .7, .3), (.6, .45, .35)), ((.7, .6, .2), (.85, .7, .55))]
    people = []
    for p in range(n_people):
        body = world.scene.add(VisualCapsule(prim_path=f"/World/person{p}_body", name=f"person{p}_body", position=np.array([1.0, 1.0, 0.9]),
                                             radius=0.18, height=0.84, color=np.array(tint[p % 4][0])))
        face = world.scene.add(VisualSphere(prim_path=f"/World/person{p}_face", name=f"person{p}_face", position=np.array([1.0, 1.0, 1.5]),
                                            radius=0.11, color=np.array(tint[p % 4][1])))
        people.append((body, face))
    # lamps fixed to the room (never on the camera: organic/sim_room.py, 2026-12-04 06:30)
    dome = UsdLux.DomeLight.Define(stage, "/World/dome")
    dome.CreateIntensityAttr(float(os.environ.get("ISAAC_DOME", 400.0)))
    for j, (a, b) in enumerate(((0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75))):
        lamp = UsdLux.SphereLight.Define(stage, f"/World/lamp{j}")
        lamp.CreateRadiusAttr(0.15)
        lamp.CreateIntensityAttr(float(os.environ.get("ISAAC_LAMP", 30000.0)))
        lamp.AddTranslateOp().Set(Gf.Vec3d(Wd * a, D * b, 2.8))
    cam = Camera(prim_path="/World/eye", position=np.array(HEAD, float), frequency=20, resolution=(W, H), orientation=_quat(0.0, 0.0))
    world.reset()
    cam.initialize()
    # the same field as the MuJoCo eye: 80 degrees from top to bottom, square points
    ha = cam.get_horizontal_aperture()
    va = ha * H / W
    cam.set_vertical_aperture(va)
    cam.set_focal_length(va / (2.0 * np.tan(np.radians(40.0))))
    cam.set_clipping_range(0.05, 50.0)
    for _ in range(30):
        world.step(render=True)
    _SC = {"world": world, "cam": cam, "furniture": furniture, "people": people, "looks": 0, "hot": 0.0, "waited": 0.0}
    return _SC


def gpu_temperature():
    try:
        return float(subprocess.run(["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.strip())
    except Exception:
        return float("nan")


class IsaacRoom(SimRoom):
    two_looks = False  # one picture a step: Isaac Sim's is the costly part, and only the frame after the step is used
    active = None
    RENDERS = int(os.environ.get("ISAAC_RENDERS", 2))  # renders before a picture is read: the picture is one render late (20:07)

    def __init__(self, seed=0, n_people=3, H=144, W=264, ears_only=False, **kw):
        self.ears_only = ears_only
        super().__init__(seed=seed, n_people=n_people, H=H, W=W, **kw)

    def _build(self, n_people):
        self.furniture = _layout(self.rng)  # the same draws as the MuJoCo room's, so the same room and the same lives after
        self.ppl = np.zeros((n_people, 3))
        if self.ears_only:
            return
        sc = _scene(self.H, self.W, max(n_people, 3))
        IsaacRoom.active = self
        for b, (x, y, h, sx, sy, mat) in zip(sc["furniture"], self.furniture):
            b.set_world_pose(position=np.array([x, y, h]))
            b.set_local_scale(np.array([2 * sx, 2 * sy, 2 * h]))

    def _place(self, i, x, y, z):
        self.ppl[i] = (x, y, z)

    def mujoco_set_head(self):  # the pose is given to the camera when it looks
        pass

    def look(self):
        if self.ears_only or IsaacRoom.active is not self:
            return None
        sc = _SC
        for i, (body, face) in enumerate(sc["people"]):
            x, y, z = self.ppl[i] if i < len(self.ppl) else (-50.0, -50.0, 0.0)
            body.set_world_pose(position=np.array([x, y, 0.9 + z]))
            face.set_world_pose(position=np.array([x, y, 1.5 + z]))
        sc["cam"].set_world_pose(position=np.array(HEAD, float), orientation=_quat(self.yaw + self.mount_yaw, self.pitch))
        for _ in range(self.RENDERS):
            sc["world"].step(render=True)
        img = sc["cam"].get_rgba()
        sc["looks"] += 1
        if sc["looks"] % 400 == 0:
            t = gpu_temperature()
            sc["hot"] = max(sc["hot"], t if t == t else 0.0)
            while t == t and t > 85.0:  # too warm: wait for the card (never seen so far)
                time.sleep(10.0)
                sc["waited"] += 10.0
                t = gpu_temperature()
                if t < 75.0:
                    break
        return np.asarray(img)[..., :3].astype(np.float32).mean(axis=2) / 255.0
