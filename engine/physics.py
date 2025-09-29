# engine/physics.py

class Physics:
    """
    A class to handle basic physics calculations for game objects.

    Attributes
    ----------
    gravity : float
        The acceleration due to gravity applied to objects.

    Methods
    -------
    apply_gravity(obj)
        Applies gravity to the given object, updating its vertical velocity and position.
    check_collision(obj1, obj2)
        Checks for collision between two objects.
    apply_force(obj, force_x, force_y)
        Applies a force to the given object, modifying its velocity.
    """

    def __init__(self, gravity=9.8):
        """
        Initializes the Physics system with a given gravity.
        """
        self.gravity = gravity

    def apply_gravity(self, obj):
        """
        Applies gravity to the given object by updating its vertical velocity and position.

        Parameters
        ----------
        obj : GameObject
            The game object to which gravity will be applied. The object must have 
            `velocity_y`, `rect`, and `on_ground` attributes that will be modified.
        """
        if not obj.on_ground:
            obj.velocity_y += self.gravity
            obj.rect.y += obj.velocity_y

            # Boundary checking (configurable)
            if obj.rect.bottom > obj.window_height:  # Use a configurable window height
                obj.rect.bottom = obj.window_height
                obj.velocity_y = 0
                obj.on_ground = True

    def check_collision(self, obj1, obj2):
        """
        Checks if two objects are colliding.

        Parameters
        ----------
        obj1, obj2 : GameObject
            The game objects to check for collision. They must have `rect` attributes.

        Returns
        -------
        bool
            True if the objects are colliding, False otherwise.
        """
        return obj1.rect.colliderect(obj2.rect)

    def apply_force(self, obj, force_x, force_y):
        """
        Applies a force to the given object, modifying its velocity.

        Parameters
        ----------
        obj : GameObject
            The game object to which the force will be applied. The object must have 
            `velocity_x`, `velocity_y`, and `mass` attributes.
        force_x, force_y : float
            The force applied in the x and y directions.
        """
        obj.velocity_x += force_x / obj.mass
        obj.velocity_y += force_y / obj.mass