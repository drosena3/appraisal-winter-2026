from odoo import models, fields


class VetMedicalRecord(models.Model):
    _name = "vet.medical.record"
    _description = "Animal Medical Record"
    _order = "date desc"


    animal_id = fields.Many2one(
        comodel_name="vet.animal",
        string="Animal",
        required=True,
        ondelete="cascade"
    )

    date = fields.Date(
        string="Date",
        required=True,
        default=fields.Date.today
    )

    record_type = fields.Char(
        string="Type",
        required=True,
    )

    description = fields.Text(
        string="Description",
    )

    notes = fields.Text(
        string="Notes",
    )
