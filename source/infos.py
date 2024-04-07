class DocumentInfos:

    title = u'Raspi-Rover Follow/Track '
    first_name = 'lieka-aphelym'
    last_name = ''
    author = f'{first_name} {last_name}'.strip()
    year = u'2024'
    month = u'Avril'
    seminary_title = u'Projet OCI'
    release = "(Version finale)"
    repository_url = "https://github.com/lieka-aphelym/raspi-rover-follow"

    @classmethod
    def date(cls):
        return cls.month + " " + cls.year

infos = DocumentInfos()