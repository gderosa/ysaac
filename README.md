

- defaults
- validation
- `super().__init__`? => prefer Protocol?
- conversion from more primitive values
- freezing of attributes (or whole objects)

When you want all those things together, `dataclasses` is not enough, `attrs` messes things up a bit, and `pydantic` is just too much...