import base64
from django.core.management import BaseCommand

from app01.models import Salt


class Command(BaseCommand):
    help = "Transform your exam key to get the correct result!"

    def add_arguments(self, parser):
        parser.add_argument("exam_key", type=str)

    def handle(self, *args, **options):
        s = Salt.objects.first()
        if s:
            ascii = f"{s.pre}{options['exam_key']}{s.post}".encode("ascii")
            base64_bytes = base64.b64encode(ascii)
            base64_string = base64_bytes.decode("ascii")
            print(base64_string)

