class Scalar {
    value: number;

    constructor(value: number) {
        this.value = Number(value);
        if (Number.isNaN(this.value)) {
            throw new Error("Scalar value cannot be NaN");
        }
    }

    valueOf(): number {
        return this.value;
    }

    toString(): string {
        return this.value.toString();
    }
}

class NonNegative extends Scalar {
    constructor(value: number) {
        super(Number(value));
        if (this.value < 0) {
            throw new Error("must be non-negative");
        }
    }
}

class Mass extends NonNegative {
    constructor(value: number) {
        super(value);
    }
}

interface Vector {
    x: number;
    y: number;
}

class Position implements Vector {
    x: number;
    y: number;

    constructor(x: number, y: number) {
        this.x = x;
        this.y = y;
    }
}

class Velocity implements Vector {
    x: number;
    y: number;

    constructor(x: number, y: number) {
        this.x = x;
        this.y = y;
    }
}

class Acceleration implements Vector {
    x: number;
    y: number;

    constructor(x: number, y: number) {
        this.x = x;
        this.y = y;
    }
}

class Force implements Vector {
    x: number;
    y: number;

    constructor(x: number, y: number) {
        this.x = x;
        this.y = y;
    }
}

class PointMass {
    mass: Mass;
    position: Position;
    velocity: Velocity;

    constructor(mass: Mass, position: Position, velocity: Velocity) {
        this.mass = mass;
        this.position = position;
        this.velocity = velocity;
    }
}

export { Scalar, NonNegative, Mass, Vector, Position, Velocity, Acceleration, Force, PointMass };
