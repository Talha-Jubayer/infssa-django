import pandas as pd
from django.core.management.base import BaseCommand
from apps.profiles.models import UserProfile

class Command(BaseCommand):
    help = 'Import user profiles from an Excel file'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='The file path of the Excel file to be imported')

    def handle(self, *args, **kwargs):
        file_path = kwargs['file_path']
        try:
            # Load the data from the Excel file
            df = pd.read_excel(file_path)

            # Convert date columns to datetime and handle NaT values
            df['Date of Birth'] = pd.to_datetime(df['Date of Birth'], errors='coerce')
            df['Date of Birth'] = df['Date of Birth'].apply(lambda x: x.date() if pd.notnull(x) else None)  # Convert to date

            # Iterate over the rows of the DataFrame and create UserProfile objects
            for index, row in df.iterrows():
                UserProfile.objects.create(
                    name=row.get('Name') if pd.notnull(row.get('Name')) else None,
                    email=row.get('Email Address') if pd.notnull(row.get('Email Address')) else None,
                    date_of_birth=row.get('Date of Birth') if pd.notnull(row.get('Date of Birth')) else None,
                    gender=row.get('Gender') if pd.notnull(row.get('Gender')) else None,
                    blood_group=row.get('Blood group') if pd.notnull(row.get('Blood group')) else None,
                    father_name=row.get("Father's Name") if pd.notnull(row.get("Father's Name")) else None,
                    mother_name=row.get("Mother's Name") if pd.notnull(row.get("Mother's Name")) else None,
                    present_address=row.get('Present address') if pd.notnull(row.get('Present address')) else None,
                    permanent_address=row.get('Permanent Address') if pd.notnull(row.get('Permanent Address')) else None,
                    infs_batch=row.get('Batch number') if pd.notnull(row.get('Batch number')) else None,
                    du_session=row.get('Session') if pd.notnull(row.get('Session')) else None,
                    degree_earned=row.get('Last degree acquired') if pd.notnull(row.get('Last degree acquired')) else None,
                    occupation=row.get('Occupation') if pd.notnull(row.get('Occupation')) else None,
                    designation=row.get('Designation') if pd.notnull(row.get('Designation')) else None,
                    organization=row.get('Organization') if pd.notnull(row.get('Organization')) else None,
                    address=row.get('Place or address of posting ') if pd.notnull(row.get('Place or address of posting ')) else None,
                    facebook=row.get('facebook') if pd.notnull(row.get('facebook')) else None,
                    linkedin=row.get('linkedin') if pd.notnull(row.get('linkedin')) else None
                )
            self.stdout.write(self.style.SUCCESS('Data imported successfully'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error importing data: {e}'))
