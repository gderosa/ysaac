class Scalar extends Number {
    constructor(value) {
        value = Number(value);
        if (Number.isNaN(value)) {
            throw new Error("Scalar value cannot be NaN");
        }
        return Object.assign(Object.create(Scalar.prototype), { _scalar: true, valueOf: () => value });
    }
}

class NonNegative extends Scalar {
    constructor(value) {
        value = Number(value);
        if (value < 0) {
            throw new Error("must be non-negative");
        }
        return Object.assign(super(value), { _nonNegative: true });
    }
}

class Mass extends NonNegative {
    constructor(value) {
        return super(value);
    }
}

class Position {
    constructor(x, y) {
        this.x = x;
        this.y = y;
    }
}

class Velocity {
    constructor(x, y) {
        this.x = x;
        this.y = y;
    }
}

class Acceleration {
    constructor(x, y) {
        this.x = x;
        this.y = y;
    }
}

class Force {
    constructor(x, y) {
        this.x = x;
        this.y = y;
    }
}

class PointMass {
    constructor(mass, position, velocity) {
        this.mass = mass;
        this.position = position;
        this.velocity = velocity;
    }
}

module.exports = { Scalar, NonNegative, Mass, Position, Velocity, Acceleration, Force, PointMass };
