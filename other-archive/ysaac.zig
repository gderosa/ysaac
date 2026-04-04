const std = @import("std");

pub const ScalarError = error{
    NaNValue,
    NegativeValue,
};

pub const Scalar = struct {
    value: f64,

    pub fn init(val: f64) ScalarError!Scalar {
        if (std.math.isNan(val)) {
            return ScalarError.NaNValue;
        }
        return Scalar{ .value = val };
    }
};

pub const NonNegative = struct {
    value: f64,

    pub fn init(val: f64) ScalarError!NonNegative {
        if (val < 0) {
            return ScalarError.NegativeValue;
        }
        return NonNegative{ .value = val };
    }
};

pub const Mass = struct {
    value: f64,

    pub fn init(val: f64) ScalarError!Mass {
        if (val < 0) {
            return ScalarError.NegativeValue;
        }
        return Mass{ .value = val };
    }
};

pub const Vector = struct {
    x: f64,
    y: f64,
};

pub const Position = struct {
    x: f64,
    y: f64,

    pub fn init(x: f64, y: f64) Position {
        return Position{ .x = x, .y = y };
    }
};

pub const Velocity = struct {
    x: f64,
    y: f64,

    pub fn init(x: f64, y: f64) Velocity {
        return Velocity{ .x = x, .y = y };
    }
};

pub const Acceleration = struct {
    x: f64,
    y: f64,

    pub fn init(x: f64, y: f64) Acceleration {
        return Acceleration{ .x = x, .y = y };
    }
};

pub const Force = struct {
    x: f64,
    y: f64,

    pub fn init(x: f64, y: f64) Force {
        return Force{ .x = x, .y = y };
    }
};

pub const PointMass = struct {
    mass: Mass,
    position: Position,
    velocity: Velocity,

    pub fn init(mass: Mass, position: Position, velocity: Velocity) PointMass {
        return PointMass{
            .mass = mass,
            .position = position,
            .velocity = velocity,
        };
    }
};
