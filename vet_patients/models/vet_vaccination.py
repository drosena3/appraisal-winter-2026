from dateutil.relativedelta import relativedelta

from odoo.exceptions import ValidationError
from odoo import models, fields, api


class VetVaccination(models.Model):
    _name = "vet.vaccination"
    _description = "Animal Vaccination"
    _order = "vaccination_date desc"


    animal_id = fields.Many2one(
        comodel_name="vet.animal",
        string="Animal",
        required=True,
        ondelete="cascade"
    )

    vaccination_date = fields.Date(
        string="Vaccination Date",
        required=True
    )

    expiration_date = fields.Date(
        string="Expiration Date",
        compute="_compute_expiration_date",
        store=True,
        help="Automatically computed based on vaccination date and default validity defined on the vaccination type."

    )

    vaccination_type_id = fields.Many2one(
        "vet.vaccination.type",
        string="Vaccination Type",
        required=True
    )

    notes = fields.Text(
        string="Notes"
    )

    is_expired = fields.Boolean(
        string="Is Expired",
        compute="_compute_is_expired",
        store=True
    )

    @api.depends('vaccination_date', 'vaccination_type_id.default_validity_months')
    def _compute_expiration_date(self):
        for record in self:
            if record.vaccination_date and record.vaccination_type_id.default_validity_months:
                record.expiration_date = record.vaccination_date + relativedelta(
                    months=record.vaccination_type_id.default_validity_months
                )
            else:
                record.expiration_date = False

    @api.depends("expiration_date")
    def _compute_is_expired(self):
        today = fields.Date.today()
        for record in self:
            if record.expiration_date:
                record.is_expired = record.expiration_date < today
            else:
                record.is_expired = False
    

    @api.constrains("vaccination_date", "expiration_date")
    def _check_dates(self):
        for record in self:
            if (
                record.vaccination_date
                and record.expiration_date
                and record.expiration_date < record.vaccination_date
            ):
                raise ValidationError(
                    "The expiration date cannot be earlier than the vaccination date."
                )
