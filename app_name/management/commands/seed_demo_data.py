from django.core.management.base import BaseCommand

from app_name.models import Alert, EmergencyContact, FloodArea, SafetyTip

NEPAL_AREAS = [
    {
        'name': 'Koshi River Basin',
        'location': 'Sunsari, Saptari & Udayapur (Province 1)',
        'risk_level': 'high',
        'description': 'Eastern Terai; frequent monsoon flooding and Koshi barrage overflow risk.',
    },
    {
        'name': 'Morang–Jhapa Terai',
        'location': 'Morang & Jhapa (Province 1)',
        'risk_level': 'high',
        'description': 'Low-lying farmlands and settlements along rivers draining the eastern hills.',
    },
    {
        'name': 'Chitwan Rapti–Narayani',
        'location': 'Chitwan & Nawalparasi (Bagmati / Gandaki)',
        'risk_level': 'medium',
        'description': 'Rapti and Narayani rivers rise quickly during heavy monsoon rain.',
    },
    {
        'name': 'Bardiya Karnali Floodplain',
        'location': 'Bardiya (Lumbini Province)',
        'risk_level': 'high',
        'description': 'Western Terai; Karnali River breaches and inundates villages in peak season.',
    },
    {
        'name': 'Kathmandu Valley (Bagmati)',
        'location': 'Kathmandu, Lalitpur & Bhaktapur',
        'risk_level': 'medium',
        'description': 'Urban flooding along Bagmati tributaries; waterlogging in dense wards.',
    },
    {
        'name': 'Pokhara Seti Corridor',
        'location': 'Kaski (Gandaki Province)',
        'risk_level': 'medium',
        'description': 'Seti River and hillside streams; flash-flood risk after intense rainfall.',
    },
    {
        'name': 'Banke–Bardiya Rapti West',
        'location': 'Banke (Lumbini Province)',
        'risk_level': 'medium',
        'description': 'Rapti River western reach; seasonal flooding affects Terai communities.',
    },
    {
        'name': 'Dang Deukhuri Valley',
        'location': 'Dang (Lumbini Province)',
        'risk_level': 'low',
        'description': 'Inner Terai valley; localized flooding from Babai and local streams.',
    },
]


class Command(BaseCommand):
    help = 'Load sample flood alert data for Nepal (development and demos).'

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Delete existing app data and re-seed.',
        )

    def handle(self, *args, **options):
        if FloodArea.objects.exists() and not options['force']:
            self.stdout.write(
                self.style.WARNING(
                    'Data already exists. Run with --force to replace with Nepal places.'
                )
            )
            return

        if options['force']:
            Alert.objects.all().delete()
            FloodArea.objects.all().delete()
            SafetyTip.objects.all().delete()
            EmergencyContact.objects.all().delete()

        areas = []
        for data in NEPAL_AREAS:
            areas.append(FloodArea.objects.create(**data))

        koshi = areas[0]
        kathmandu = areas[4]

        Alert.objects.create(
            title='Koshi monsoon watch',
            message='Water level rising in Sunsari. Avoid riverbanks and follow local ward alerts.',
            area=koshi,
            severity='high',
        )
        Alert.objects.create(
            title='Heavy rainfall — Kathmandu Valley',
            message='Expect waterlogging in low-lying roads. Clear drains near your home if safe to do so.',
            area=kathmandu,
            severity='medium',
        )

        SafetyTip.objects.create(
            title='Before monsoon (Nepal)',
            content='Store grains and medicines above flood level. Know your ward evacuation point and keep a charged phone.',
        )
        SafetyTip.objects.create(
            title='During a flood',
            content='Do not cross flooded roads or rivers. Move to higher ground and listen to FM radio or local authorities.',
        )

        EmergencyContact.objects.create(
            name='Nepal Police',
            phone='100',
            organization='National emergency',
        )
        EmergencyContact.objects.create(
            name='Ambulance',
            phone='102',
            organization='Medical emergency',
        )
        EmergencyContact.objects.create(
            name='Fire Brigade',
            phone='101',
            organization='Fire emergency',
        )
        EmergencyContact.objects.create(
            name='National Emergency Operation Center',
            phone='1155',
            organization='Government of Nepal — disaster coordination',
        )

        self.stdout.write(self.style.SUCCESS(f'Nepal demo data created ({len(areas)} areas).'))
