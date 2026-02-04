from odoo import models, fields

class VetAnimal(models.Model):
    _name = "vet.animal"
    _description = "Veterinary Patient - Animal"
    _order = "name"

    name = fields.Char(
        string="Name",
        required=True
    )

    nickname = fields.Char(
        string="Nickname"
    )

    pedigree_number = fields.Char(
        string="Pedigree Registration Number"
    )

    chip_number = fields.Integer(
        string="Microchip Number",
        index=True,
        help="Enter the microchip number using digits only, without spaces."
    )

    species = fields.Selection(
        selection=[
            ('dog', 'Dog'),
            ('cat', 'Cat'),
        ],
        string="Species",
    )

    gender = fields.Selection(
        selection=[
            ('male', 'Male'),
            ('female', 'Female'),
        ],
        string="Gender"
    )

    birth_date = fields.Date(
        string="Birth Date"
    )

    species_id = fields.Many2one(
        "vet.species",
        string="Species",
        required=True
    )

    owner_ids = fields.Many2many(
        comodel_name="res.partner",
        relation="vet_animal_owner_rel",
        column1="animal_id",
        column2="partner_id",
        string="Owners"
    )

    vaccination_ids = fields.One2many(
        comodel_name="vet.vaccination",
        inverse_name="animal_id",
        string="Vaccinations"
    )

    medical_record_ids = fields.One2many(
        comodel_name="vet.medical.record",
        inverse_name="animal_id",
        string="Medical Records"
    )

    _sql_constraints = [
        (
            "unique_chip_number",
            "unique(chip_number)",
            "The microchip number must be unique."
        ),
    ]

    def create(self, vals):
        results =  super().create(vals)
        for result in results:
            owner_ids = result.owner_ids
            for owner in owner_ids:
                if not owner.is_animal_owner:
                    owner.is_animal_owner = True
        return results

    # TODO - logic for remove (3, id) in owner_ids
    def write(self, vals):
        result =  super().write(vals)
        for rec in self:
            owner_ids = rec.owner_ids
            for owner in owner_ids:
                if not owner.is_animal_owner:
                    owner.is_animal_owner = True
        return result
    
    # TODO
    # - When a microchip number is entered, check https://www.help4pet.cz/
    # - If found, fill in animal info automatically
    # - Test with microchip: 981020002991984
