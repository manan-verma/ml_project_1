from setuptools import find_packages, setup
from typing import List

#this function will take file name as string and will return a list of strings:

#-e . ko req mein add krne se setup automatic run hoga ab
#so remove -e . also in setup.py
HYPEN_E_DOT = '-e .'

def get_requirements(file_path: str)-> List[str]:
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()

        #next line read krne se phele ek \n aata h default so remove that

        requirements = [req.replace("\n", "") for req in requirements]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

    return requirements


setup(
    name='mlproject',
    version='0.0.1',
    author= 'Manan',
    author_email= 'mananav123@gmail.com',
    packages= find_packages(),
    install_requires= get_requirements('requirements.txt')
)
