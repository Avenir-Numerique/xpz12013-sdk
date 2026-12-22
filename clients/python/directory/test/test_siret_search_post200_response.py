# coding: utf-8

"""
    AFNOR Directory Service

     The __Directory Service__ API allows you to: - View and search for companies (SIREN) - View and search for establishments (SIRET) - View, and search for routing codes - View, and search for directory entries  **Authentication :** Each endpoint must be called with an access token (Bearer). This token is retrieved by a call to a token URL.  --- ## Siren  Company by Siren number  - `POST /siren/search` => Search for companies (legal unit) meeting all the criteria passed as parameters, potentially multiple results returned.   - Permissions : _according to your permissions_   - **Request Body** : `{ <search criteria in JSON format> }`     - filters : the list of filters to apply to the search.     - sorting : sorting criteria by field with ascending or descending value.     - fields : the list of fields expected in the response.     - limit : the maximum number of results to return.     - ignore : a number designating the offset to apply to the returned results. Useful for pagination.   - Réponse : a paginated list of siren resources (legal unit).  - `GET /siren/code-insee:{siren}` => Consult a siren (legal unit) identified by a siren passed as a parameter.   - Permissions : _according to your permissions_   - Mandatory parameter: a SIREN number.   - Response : the details of a siren resource (legal unit).  ### Scenarios  Example scenarios :  1. `POST /siren/search` => Search for companies (legal units) meeting all the criteria passed as parameters, potentially returning multiple results.  2. `GET /siren/code-insee:{siren}` => Get company details.  --- ## Siret  Facility by SIRET number  - `POST /siret/search` =>  Search for establishments meeting all of the criteria passed as parameters, potentially returning multiple results.   - Permissions : _according to your permissions_   - **Request body** : `{ <search criteria in JSON format> }`     - filters: the list of filters to apply to the search.     - sorting: sort criteria by field with ascending or descending value.     - fields: the list of fields expected in the response.     - include: the list of relationships (siren) to include in the returned results.     - limit: the maximum number of results to return.     - ignore: A number designating the offset to apply to the returned results. Useful for pagination.   - Response : a paginated list of SIRET (facility) resources.  - `GET /siret/code-insee:{siret}` => Get a SIRET (facility) identified by SIRET.   - Permissions : _according to your permissions_   - Mandatory parameter: a SIRET number.   - Response : the details of a SIRET resource (facility).  ### Scenarios  Example scenarios :  1. `POST /siret/search` => Search for establishments meeting all of the criteria passed as parameters, potentially returning multiple results.  2. `GET /siret/code-insee:{siret}` => Get the facility details.  --- ## Routing Code  - `POST /routing-code/search` => Search for routing codes that meet all the criteria passed as parameters, potentially returning multiple results.   - Permissions : _according to your permissions_   - **Request body** : `{ <search criteria in JSON format> }`     - filters: the list of filters to apply to the search.     - sorting: sort criteria by field with ascending or descending value.     - fields: the list of fields expected in the response.     - limit: the maximum number of results to return     - ignore: A number designating the offset to apply to the returned results. Useful for pagination.   - Response : a paginated list of routing code resources.  - `GET /routing-code/siret:{siret}/code:{routing-identifier}` => Consult the routing code identified by the SIRET and a routing identifier.   - Permissions : _according to your permissions_   - Mandatory parameter: the SIRET number of the routing code for which you wish to obtain details.    - Mandatory parameter: the routing identifier for which you want to obtain details.   - Response : the detail of a routing code.  ### Scenarios  Example scenarios :  1. `POST /routing-code/search` => Search for routing codes that meet all the criteria passed as parameters, potentially returning multiple results.  2. `GET /routing-code/siret:{siret}/code:{routing-identifier}` => Get the details of a routing code by SIRET and a routing identifier. --- ## Directory Line  The directory line is the location at which the recipient wishes to receive his invoices (SIREN or SIREN/SIRET or SIREN/SIRET/routingIdentifier). The routing identifier can be a service code, a GLN 0224 code, an ODETTE 0088 code or an internal management code used by the recipient.  - `POST /directory-line/search` => Search for directory lines that meet all the criteria passed as parameters, potentially returning multiple results.   - Permissions : _according to your permissions_   - **Request body** : `{ <search criteria in JSON format> }`     - filters: the list of filters to apply to the search.     - sorting: sort criteria by field with ascending or descending value.     - fields: the list of fields expected in the response.     - limit: the maximum number of results to return     - ignore: A number designating the offset to apply to the returned results. Useful for pagination.   - Response : a paginated list of directory-line resources  - `GET /directory-line/code:{addressing-identifier}` => Get a line in the directory identified by an address identifier.   - Permissions : _according to your permissions_   -Mandatory parameter: un identifiant addressage.   - Response : the detail of a directory line.  ### Scenarios  Example scenarios :    1. `POST /directory-line/search` => Search for directory lines that meet all the criteria passed as parameters, potentially returning multiple results.    2. `GET /directory-line/code:{addressing-identifier}` => Get a directory line.  --- ## Supervisor  - `GET /healthcheck` => Check if the Directory API is online.   - Permissions : _according to your permissions_   History:   - `1.0.0` : First release   - `1.1.0` : Fixes following SG5 meeting     - Remove the concept of history     - Remove the platformRegistrationNumber, effectiveEndDate, dateFrom and dateTo from the available filters, the payloads and the responses     - Remove PUT /v1/directory-line/id-instance:{id-instance}     - Add the major version number in the path      - Remove the PPF-affiliations from the headers     - Standardize the language so that no French remains in the SWAGGER     - Standardize the responses from GET /v1/siret/id-instance:{id-instance} and GET /v1/siret/code-insee:{siren}     - Modify the routingCode regex     - Change PDP to PA     - Translate PPF and PA into a UNTDID 3035 code   - `1.2.0` : Fixes following 2026/01/12 SG5 meeting     - __WARNING: Breaking changes occured in this version__     - Remove POST /v1/directory-line     - Remove DELETE /v1/directory-line/id-instance:{id-instance}     - Remove PATCH /v1/directory-line/id-instance:{id-instance}     - Remove GET /v1/siren/id-instance:{id-instance}     - Remove GET /v1/siret/id-instance:{id-instance}     - Remove GET /v1/routing-code/id-instance:{id-instance}     - Remove GET /v1/directory-line/id-instance:{id-instance}     - Remove id-instance from the ressource fields     - Change platformStatus into directoryLineStatus     - Add Upcoming as a directoryLineStatus option      - Add OAuth2 security scheme     - Remove Accept-language and Content-Language from the header     - Change diffusible into salesProspectingForbidden     - Add 204 response for search routes   - `1.3.0` : Fixes following SG5 meeting     - Add directoryLineStatus to the GET /v1/directory-line/code:{addressing-identifier} response     - Remove 206 response for search route     - Add include to the POST /v1/directory-line/search     - Add base path in server URL     - Add instructions to included legalUnit and facility     - Change behavior for nb of returned results (-1 if not managed)     - Remove 204 error codes for search routes     - Set default ignore to 0     - Add startWith operator to businessName, name, addressLines and postalCode     - Match exemple and schema for order (sorting)   - `1.4.0` : No changes, identical to version 1.3.0 

    The version of the OpenAPI document: 1.4.0
    Contact: sg5@afnor.org
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


import unittest

from neotimo_xpz12013_directory.models.siret_search_post200_response import SiretSearchPost200Response

class TestSiretSearchPost200Response(unittest.TestCase):
    """SiretSearchPost200Response unit test stubs"""

    def setUp(self):
        pass

    def tearDown(self):
        pass

    def make_instance(self, include_optional) -> SiretSearchPost200Response:
        """Test SiretSearchPost200Response
            include_optional is a boolean, when False only required
            params are included, when True both required and
            optional params are included """
        # uncomment below to create an instance of `SiretSearchPost200Response`
        """
        model = SiretSearchPost200Response()
        if include_optional:
            return SiretSearchPost200Response(
                search = neotimo_xpz12013_directory.models.search_siret.searchSiret(
                    filters = neotimo_xpz12013_directory.models.search_siret_filters.searchSiretFilters(
                        siret = neotimo_xpz12013_directory.models.search_siret_filters_siret.searchSiretFiltersSiret(
                            op = 'strict', 
                            value = '70204275500000', ), 
                        siren = neotimo_xpz12013_directory.models.search_siren_filters_siren.searchSirenFiltersSiren(), 
                        facility_type = neotimo_xpz12013_directory.models.search_siret_filters_facility_type.searchSiretFiltersFacilityType(), 
                        name = neotimo_xpz12013_directory.models.search_siret_filters_name.searchSiretFiltersName(), 
                        address_lines = neotimo_xpz12013_directory.models.search_siret_filters_address_lines.searchSiretFiltersAddressLines(), 
                        postal_code = neotimo_xpz12013_directory.models.search_siret_filters_postal_code.searchSiretFiltersPostalCode(), 
                        country_subdivision = neotimo_xpz12013_directory.models.search_siret_filters_country_subdivision.searchSiretFiltersCountrySubdivision(), 
                        locality = neotimo_xpz12013_directory.models.search_siret_filters_locality.searchSiretFiltersLocality(), 
                        administrative_status = neotimo_xpz12013_directory.models.search_siret_filters_administrative_status.searchSiretFiltersAdministrativeStatus(), ), 
                    sorting = [{"field":"siret","order":"ascending"},{"field":"name","order":"descending"}], 
                    fields = ["siret","siren","name","facilityType","administrativeStatus","siretInstructions","address","pmStatus","pmOnly","managesPaymentStatus","managesLegalCommitment","managesLegalCommitmentOrService","serviceCodeStatus"], 
                    include = ["siren"], 
                    limit = 50, 
                    ignore = 0, ),
                total_number_of_results = 1500,
                results = [
                    neotimo_xpz12013_directory.models.facility_payload_history.facilityPayloadHistory(
                        siret = '70204275500240', 
                        siren = '702042755', 
                        name = 'Boulangerie Pascale', 
                        facility_type = 'P', 
                        administrative_status = 'A', 
                        siret_instructions = neotimo_xpz12013_directory.models.siret_instructions.siretInstructions(
                            is_sales_prospecting_forbidden = False, ), 
                        address = neotimo_xpz12013_directory.models.address_read.addressRead(
                            address_line1 = '16 BIS RUE HENRI BARBUSSE', 
                            address_line2 = 'CEDEX 1', 
                            address_line3 = 'Bâtiment le Callipso', 
                            postal_code = '38100', 
                            country_subdivision = 'Bretagne', 
                            locality = 'Grenoble', 
                            country_code = 'FR', 
                            country_name = 'France', ), 
                        b2g_additional_data = neotimo_xpz12013_directory.models.facility_payload_history_ule_b2g_additional_data.facilityPayloadHistoryUleB2gAdditionalData(
                            pm = True, 
                            pm_only = True, 
                            manages_payment_status = True, 
                            manages_legal_commitment_code = True, 
                            manages_legal_commitment_or_service_code = True, 
                            service_code_status = True, ), 
                        legal_unit = neotimo_xpz12013_directory.models.legal_unit_payload_included.legalUnitPayloadIncluded(
                            siren = '702042755', 
                            business_name = 'Boulangerie Pascale', 
                            entity_type = 'Public', 
                            instructions = neotimo_xpz12013_directory.models.siren_instructions.sirenInstructions(
                                is_sales_prospecting_forbidden = False, ), ), )
                    ]
            )
        else:
            return SiretSearchPost200Response(
        )
        """

    def testSiretSearchPost200Response(self):
        """Test SiretSearchPost200Response"""
        # inst_req_only = self.make_instance(include_optional=False)
        # inst_req_and_optional = self.make_instance(include_optional=True)

if __name__ == '__main__':
    unittest.main()
