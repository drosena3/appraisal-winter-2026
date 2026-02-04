from odoo import models, fields


class VetSpecies(models.Model):
    _name = "vet.species"
    _description = "Animal Species"
    _order = "name"

    name = fields.Char(
        string="Name",
        required=True,
        translate=True
    )

    active = fields.Boolean(
        default=True
    )

    _sql_constraints = [
        (
            "unique_species_name",
            "unique(name)",
            "The species name must be unique."
        ),
    ]