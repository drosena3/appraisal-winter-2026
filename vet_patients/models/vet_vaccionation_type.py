from odoo import models, fields


class VetVaccinationType(models.Model):
    _name = "vet.vaccination.type"
    _description = "Vaccination Type"
    _order = "name"

    name = fields.Char(
        string="Name",
        required=True
    )

    is_rabies = fields.Boolean(
        string="Rabies Vaccination",
        help="Indicates whether this vaccination type is for rabies."
    )

    default_validity_months = fields.Integer(
        string="Default Validity (Months)",
        help= "Optional default validity duration in months."   
    )
