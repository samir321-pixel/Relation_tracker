"""
Generate instances of the ChannelPreference model.

Factory class to create and set up instances of the ChannelPreference model
using predefined or random values for testing or seeding databases.

Attributes:
    Meta:
        model (Type[ChannelPreference]): The model associated with the factory.
"""
from common.models import ChannelPreference
from factory.django import DjangoModelFactory


class ChannelPreferenceFactory(DjangoModelFactory):
    """
    Generate instances of the ChannelPreference model.

    Factory class to create and set up instances of the ChannelPreference model
    using predefined or random values for testing or seeding databases.

    Attributes:
        Meta:
           Contains metadata such as the model to associate with the factory.

    """

    class Meta:
        model = ChannelPreference
