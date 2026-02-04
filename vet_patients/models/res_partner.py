from odoo import api, models, fields
from datetime import date, timedelta


class ResPartner(models.Model):
    _inherit = "res.partner"

    is_animal_owner = fields.Boolean(
        string="Animal Owner",
        help="Marks the partner as an owner of one or more animals.",
        readonly=True
    )

    receive_newsletter = fields.Boolean(
        string="Newsletter",
        help="Partner wants to receive general newsletter emails."
    )

    remind_rabies = fields.Boolean(
        string="Rabies Vaccination Reminder",
        help="Receive reminders for rabies vaccination."
    )

    remind_optional = fields.Boolean(
        string="Optional Vaccination Reminder",
        help="Receive reminders for non-mandatory vaccinations."
    )

    #TODO - Test if works as intended
    @api.model
    def send_vaccination_reminders(self):
        today = date.today()
        reminder_days = 14 
        reminder_date = today + timedelta(days=reminder_days)

        template = self.env.ref('vet_patients.email_template_vaccination_reminder')
        vaccinations = self.env['vet.vaccination'].search([
            ('expiration_date', '>=', today),
            ('expiration_date', '<=', reminder_date),
            ('animal_id.owner_ids', '!=', False)
        ])

        for vac in vaccinations:
            context = {
                'vaccination_type_name': vac.vaccination_type_id.name, 
                'expiration_date': vac.expiration_date,
                'animal_name': vac.animal_id.name,
            }
            animal = vac.animal_id
            for owner in animal.owner_ids:
                if vac.vaccination_type_id.is_rabies and owner.remind_rabies:
                    template.with_context(context).send_mail(owner.id, force_send=True)
                elif not vac.vaccination_type_id.is_rabies and owner.remind_optional:
                    template.with_context(context).send_mail(owner.id, force_send=True)
    
    #TODO - Test if works as intended
    @api.model
    def send_newsletter(self):
        template = self.env.ref('vet_patients.email_template_newsletter')
        owners = self.env['res.partner'].search([('receive_newsletter', '=', True)])
        for owner in owners:
            template.send_mail(owner.id, force_send=True)
