# -*- coding: utf-8 -*-
{
    'name': "Patients - Veterinary Management",
    'version': "19.0.0.0.1",
    'summary': "Manage animals, vaccinations, medical records, and owners for veterinary clinics",
    'description': """
Veterinary Patients Management

This module allows veterinary clinics to manage:
- Animals (dogs, cats, etc.) with details like chip number, species, breed, date of birth
- Vaccinations with types, dates, and expiration reminders
- Medical records with types and descriptions
- Owners / contacts with notification preferences
- Reminders for rabies and optional vaccinations
""",
    'author': "Ondřej Čech",
    'category': 'Healthcare',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'contacts',
        'mail',
    ],
    'data': [

        # Data
        'data/ir_cron.xml',
        'data/mail_template.xml',

        # Security
        'security/vet_security.xml',
        'security/ir.model.access.csv',

        # Views
        'views/owners_views.xml',
        'views/vet_animal_views.xml',
        'views/vet_species_views.xml',
        'views/vet_vaccination_views.xml',
        'views/vet_vaccination_type_views.xml',
        'views/vet_medical_record_views.xml',
        'views/res_partner_views.xml',
        'views/menus.xml',

    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
