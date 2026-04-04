#ifndef YSAAC_H
#define YSAAC_H

#include <stdexcept>
#include <cmath>

class Scalar {
protected:
    double value;

public:
    Scalar(double val) : value(val) {
        if (std::isnan(val)) {
            throw std::invalid_argument("Scalar value cannot be NaN");
        }
    }

    virtual ~Scalar() = default;

    double getValue() const {
        return value;
    }

    operator double() const {
        return value;
    }
};

class NonNegative : public Scalar {
public:
    NonNegative(double val) : Scalar(val) {
        if (value < 0) {
            throw std::invalid_argument("must be non-negative");
        }
    }

    virtual ~NonNegative() = default;
};

class Mass : public NonNegative {
public:
    Mass(double val) : NonNegative(val) {}

    virtual ~Mass() = default;
};

struct Vector {
    double x;
    double y;

    Vector(double x = 0, double y = 0) : x(x), y(y) {}
};

struct Position : public Vector {
    Position(double x = 0, double y = 0) : Vector(x, y) {}
};

struct Velocity : public Vector {
    Velocity(double x = 0, double y = 0) : Vector(x, y) {}
};

struct Acceleration : public Vector {
    Acceleration(double x = 0, double y = 0) : Vector(x, y) {}
};

struct Force : public Vector {
    Force(double x = 0, double y = 0) : Vector(x, y) {}
};

class PointMass {
public:
    Mass mass;
    Position position;
    Velocity velocity;

    PointMass(const Mass& m, const Position& pos, const Velocity& vel)
        : mass(m), position(pos), velocity(vel) {}
};

#endif // YSAAC_H
