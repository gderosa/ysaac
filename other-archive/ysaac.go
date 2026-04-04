package ysaac

import (
	"fmt"
	"math"
)

// Scalar represents a float64 value
type Scalar float64

// NewScalar creates a new Scalar value
func NewScalar(value float64) (Scalar, error) {
	if math.IsNaN(value) {
		return 0, fmt.Errorf("scalar value cannot be NaN")
	}
	return Scalar(value), nil
}

// NonNegative represents a non-negative scalar value
type NonNegative struct {
	value float64
}

// NewNonNegative creates a new NonNegative value
func NewNonNegative(value float64) (NonNegative, error) {
	if value < 0 {
		return NonNegative{}, fmt.Errorf("must be non-negative")
	}
	return NonNegative{value: value}, nil
}

// Value returns the underlying float64 value
func (n NonNegative) Value() float64 {
	return n.value
}

// Mass represents a mass value (non-negative)
type Mass struct {
	NonNegative
}

// NewMass creates a new Mass value
func NewMass(value float64) (Mass, error) {
	nn, err := NewNonNegative(value)
	if err != nil {
		return Mass{}, err
	}
	return Mass{NonNegative: nn}, nil
}

// Vector represents a 2D vector
type Vector struct {
	X float64
	Y float64
}

// Position represents a position in 2D space
type Position struct {
	Vector
}

// NewPosition creates a new Position
func NewPosition(x, y float64) Position {
	return Position{Vector: Vector{X: x, Y: y}}
}

// Velocity represents a velocity in 2D space
type Velocity struct {
	Vector
}

// NewVelocity creates a new Velocity
func NewVelocity(x, y float64) Velocity {
	return Velocity{Vector: Vector{X: x, Y: y}}
}

// Acceleration represents an acceleration in 2D space
type Acceleration struct {
	Vector
}

// NewAcceleration creates a new Acceleration
func NewAcceleration(x, y float64) Acceleration {
	return Acceleration{Vector: Vector{X: x, Y: y}}
}

// Force represents a force in 2D space
type Force struct {
	Vector
}

// NewForce creates a new Force
func NewForce(x, y float64) Force {
	return Force{Vector: Vector{X: x, Y: y}}
}

// PointMass represents a point mass in 2D space
type PointMass struct {
	Mass     Mass
	Position Position
	Velocity Velocity
}

// NewPointMass creates a new PointMass
func NewPointMass(mass Mass, position Position, velocity Velocity) PointMass {
	return PointMass{
		Mass:     mass,
		Position: position,
		Velocity: velocity,
	}
}
