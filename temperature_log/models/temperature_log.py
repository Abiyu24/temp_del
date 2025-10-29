from odoo import models, fields, api,_
from odoo.exceptions import UserError


class TemperatureLog(models.Model):
    _name = 'temperature.log'
    _description = 'Temperature Log Register'
    _rec_name = 'TL_reference'
    _inherit = ['mail.thread']



    TL_reference = fields.Char(' Reference', required=True, copy=False, readonly=True,
                                default=lambda self: _('New'))
    week_from = fields.Date(string='Week From', required=True)
    week_to = fields.Date(string='Week To', required=True)
    effective_date = fields.Date('Effective Date', default='2022-11-01')
    issue_no = fields.Char('Issue No', default='01')
    document_no = fields.Selection([
        ('DIT_PL_OF_43', 'DIT/PL/OF/43'),
        ('DIT_PL_OF_58', 'DIT/PL/OF/58'),
        ('DIT_PL_OF_39', 'DIT/PL/OF/39'),
        ('DIT_PL_OF_52', 'DIT/PL/OF/52'),
        ('DIT_PL_OF_29', 'DIT/PL/OF/29'),
        ('DIT_PL_OF_27', 'DIT/PL/OF/27'),
    ], string='Document', default='DIT_PL_OF_27', required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('done', 'Completed')
    ], string='State', default='draft', tracking=True)
    room_temperature = fields.Float(string='Room Temperature')
    remarks = fields.Text(string='Remarks')
    #checked_by = fields.Char(string='Checked By')
    #ignature = fields.Binary(string='Signature')

    checked_by = fields.Char(string='Checked By')
    signature = fields.Binary(string='Signature')
    temperature_log_line_ids = fields.One2many('temperature.log.line', 'temperature_log_id', string='Daily Temperature Readings')

    @api.model
    def create(self, vals):
        if vals.get('TL_reference', _('New')) == _('New'):
            vals['TL_reference'] = self.env['ir.sequence'].next_by_code('temperature.log.seq') or _('New')
        record = super().create(vals)
        return record

    #def action_submit(self):
     #   self.write({'state': 'submitted'})
    def action_submit(self):
        # Validate that we have readings for all days
        days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
        for day in days:
            day_lines = self.temperature_log_line_ids.filtered(lambda l: l.day_of_week == day)
            if not day_lines:
                raise UserError(_("Please add temperature readings for %s.") % day.capitalize())

        self.write({'state': 'submitted'})
        
    def action_reset_to_draft(self):
        self.write({'state': 'draft'})
        
    def action_approved(self):
        self.ensure_one()
        if not self.approved_by:
            self.write({'approved_by': self.env.user.id})
        self.write({'state': 'approved'})


class TemperatureLogLine(models.Model):
    _name = 'temperature.log.line'
    _description = 'Temperature Log Register Line'

    refrigerator_no = fields.Selection([
        ('f1_freezer', 'F1 Freezer'),
        ('f1_refrigerator', 'F1 Refrigerator'),
        ('f2_refrigerator', 'F2 Refrigerator'),
        ('f3', 'F3'),
        ('f4', 'F4'),
        ('room_temperature', 'Room Temperature'),
    ], string='Refrigerator No', default='f1_freezer', required=True)

    day_of_week= fields.Selection([
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
        ('saturday', 'Saturday'),
    ], string='Day of Week',default='monday', required=True)

    time = fields.Datetime(string='Time', required=True, default=fields.Datetime.now)

    morning_reading = fields.Float(string='Morning',required=True)
    afternoon_reading = fields.Float(string='Afternoon', required=True)
    #time=fields.Date(string='Time',required=True)
    remark = fields.Text(string='Remark')
    #temperature_log_ids = fields.Many2one('temperature.log', 'temperature_log_line_ids')
    temperature_log_id = fields.Many2one(
        'temperature.log',
        string='Temperature Log',
        required=True,
        ondelete='cascade'
    )
    
    
    