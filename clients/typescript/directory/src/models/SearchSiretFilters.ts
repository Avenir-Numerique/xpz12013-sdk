/* tslint:disable */
/* eslint-disable */
/**
 * AFNOR Directory Service
 *  The __Directory Service__ API allows you to: - View and search for companies (SIREN) - View and search for establishments (SIRET) - View, and search for routing codes - View, and search for directory entries  **Authentication :** Each endpoint must be called with an access token (Bearer). This token is retrieved by a call to a token URL.  --- ## Siren  Company by Siren number  - `POST /siren/search` => Search for companies (legal unit) meeting all the criteria passed as parameters, potentially multiple results returned.   - Permissions : _according to your permissions_   - **Request Body** : `{ <search criteria in JSON format> }`     - filters : the list of filters to apply to the search.     - sorting : sorting criteria by field with ascending or descending value.     - fields : the list of fields expected in the response.     - limit : the maximum number of results to return.     - ignore : a number designating the offset to apply to the returned results. Useful for pagination.   - Réponse : a paginated list of siren resources (legal unit).  - `GET /siren/code-insee:{siren}` => Consult a siren (legal unit) identified by a siren passed as a parameter.   - Permissions : _according to your permissions_   - Mandatory parameter: a SIREN number.   - Response : the details of a siren resource (legal unit).  ### Scenarios  Example scenarios :  1. `POST /siren/search` => Search for companies (legal units) meeting all the criteria passed as parameters, potentially returning multiple results.  2. `GET /siren/code-insee:{siren}` => Get company details.  --- ## Siret  Facility by SIRET number  - `POST /siret/search` =>  Search for establishments meeting all of the criteria passed as parameters, potentially returning multiple results.   - Permissions : _according to your permissions_   - **Request body** : `{ <search criteria in JSON format> }`     - filters: the list of filters to apply to the search.     - sorting: sort criteria by field with ascending or descending value.     - fields: the list of fields expected in the response.     - include: the list of relationships (siren) to include in the returned results.     - limit: the maximum number of results to return.     - ignore: A number designating the offset to apply to the returned results. Useful for pagination.   - Response : a paginated list of SIRET (facility) resources.  - `GET /siret/code-insee:{siret}` => Get a SIRET (facility) identified by SIRET.   - Permissions : _according to your permissions_   - Mandatory parameter: a SIRET number.   - Response : the details of a SIRET resource (facility).  ### Scenarios  Example scenarios :  1. `POST /siret/search` => Search for establishments meeting all of the criteria passed as parameters, potentially returning multiple results.  2. `GET /siret/code-insee:{siret}` => Get the facility details.  --- ## Routing Code  - `POST /routing-code/search` => Search for routing codes that meet all the criteria passed as parameters, potentially returning multiple results.   - Permissions : _according to your permissions_   - **Request body** : `{ <search criteria in JSON format> }`     - filters: the list of filters to apply to the search.     - sorting: sort criteria by field with ascending or descending value.     - fields: the list of fields expected in the response.     - limit: the maximum number of results to return     - ignore: A number designating the offset to apply to the returned results. Useful for pagination.   - Response : a paginated list of routing code resources.  - `GET /routing-code/siret:{siret}/code:{routing-identifier}` => Consult the routing code identified by the SIRET and a routing identifier.   - Permissions : _according to your permissions_   - Mandatory parameter: the SIRET number of the routing code for which you wish to obtain details.    - Mandatory parameter: the routing identifier for which you want to obtain details.   - Response : the detail of a routing code.  ### Scenarios  Example scenarios :  1. `POST /routing-code/search` => Search for routing codes that meet all the criteria passed as parameters, potentially returning multiple results.  2. `GET /routing-code/siret:{siret}/code:{routing-identifier}` => Get the details of a routing code by SIRET and a routing identifier. --- ## Directory Line  The directory line is the location at which the recipient wishes to receive his invoices (SIREN or SIREN/SIRET or SIREN/SIRET/routingIdentifier). The routing identifier can be a service code, a GLN 0224 code, an ODETTE 0088 code or an internal management code used by the recipient.  - `POST /directory-line/search` => Search for directory lines that meet all the criteria passed as parameters, potentially returning multiple results.   - Permissions : _according to your permissions_   - **Request body** : `{ <search criteria in JSON format> }`     - filters: the list of filters to apply to the search.     - sorting: sort criteria by field with ascending or descending value.     - fields: the list of fields expected in the response.     - limit: the maximum number of results to return     - ignore: A number designating the offset to apply to the returned results. Useful for pagination.   - Response : a paginated list of directory-line resources  - `GET /directory-line/code:{addressing-identifier}` => Get a line in the directory identified by an address identifier.   - Permissions : _according to your permissions_   -Mandatory parameter: un identifiant addressage.   - Response : the detail of a directory line.  ### Scenarios  Example scenarios :    1. `POST /directory-line/search` => Search for directory lines that meet all the criteria passed as parameters, potentially returning multiple results.    2. `GET /directory-line/code:{addressing-identifier}` => Get a directory line.  --- ## Supervisor  - `GET /healthcheck` => Check if the Directory API is online.   - Permissions : _according to your permissions_   History:   - `1.0.0` : First release   - `1.1.0` : Fixes following SG5 meeting     - Remove the concept of history     - Remove the platformRegistrationNumber, effectiveEndDate, dateFrom and dateTo from the available filters, the payloads and the responses     - Remove PUT /v1/directory-line/id-instance:{id-instance}     - Add the major version number in the path      - Remove the PPF-affiliations from the headers     - Standardize the language so that no French remains in the SWAGGER     - Standardize the responses from GET /v1/siret/id-instance:{id-instance} and GET /v1/siret/code-insee:{siren}     - Modify the routingCode regex     - Change PDP to PA     - Translate PPF and PA into a UNTDID 3035 code   - `1.2.0` : Fixes following 2026/01/12 SG5 meeting     - __WARNING: Breaking changes occured in this version__     - Remove POST /v1/directory-line     - Remove DELETE /v1/directory-line/id-instance:{id-instance}     - Remove PATCH /v1/directory-line/id-instance:{id-instance}     - Remove GET /v1/siren/id-instance:{id-instance}     - Remove GET /v1/siret/id-instance:{id-instance}     - Remove GET /v1/routing-code/id-instance:{id-instance}     - Remove GET /v1/directory-line/id-instance:{id-instance}     - Remove id-instance from the ressource fields     - Change platformStatus into directoryLineStatus     - Add Upcoming as a directoryLineStatus option      - Add OAuth2 security scheme     - Remove Accept-language and Content-Language from the header     - Change diffusible into salesProspectingForbidden     - Add 204 response for search routes   - `1.3.0` : Fixes following SG5 meeting     - Add directoryLineStatus to the GET /v1/directory-line/code:{addressing-identifier} response     - Remove 206 response for search route     - Add include to the POST /v1/directory-line/search     - Add base path in server URL     - Add instructions to included legalUnit and facility     - Change behavior for nb of returned results (-1 if not managed)     - Remove 204 error codes for search routes     - Set default ignore to 0     - Add startWith operator to businessName, name, addressLines and postalCode     - Match exemple and schema for order (sorting)   - `1.4.0` : No changes, identical to version 1.3.0 
 *
 * The version of the OpenAPI document: 1.4.0
 * Contact: sg5@afnor.org
 *
 * NOTE: This class is auto generated by OpenAPI Generator (https://openapi-generator.tech).
 * https://openapi-generator.tech
 * Do not edit the class manually.
 */

import { mapValues } from '../runtime';
import type { SearchSiretFiltersAdministrativeStatus } from './SearchSiretFiltersAdministrativeStatus';
import {
    SearchSiretFiltersAdministrativeStatusFromJSON,
    SearchSiretFiltersAdministrativeStatusFromJSONTyped,
    SearchSiretFiltersAdministrativeStatusToJSON,
    SearchSiretFiltersAdministrativeStatusToJSONTyped,
} from './SearchSiretFiltersAdministrativeStatus';
import type { SearchSiretFiltersLocality } from './SearchSiretFiltersLocality';
import {
    SearchSiretFiltersLocalityFromJSON,
    SearchSiretFiltersLocalityFromJSONTyped,
    SearchSiretFiltersLocalityToJSON,
    SearchSiretFiltersLocalityToJSONTyped,
} from './SearchSiretFiltersLocality';
import type { SearchSiretFiltersAddressLines } from './SearchSiretFiltersAddressLines';
import {
    SearchSiretFiltersAddressLinesFromJSON,
    SearchSiretFiltersAddressLinesFromJSONTyped,
    SearchSiretFiltersAddressLinesToJSON,
    SearchSiretFiltersAddressLinesToJSONTyped,
} from './SearchSiretFiltersAddressLines';
import type { SearchSiretFiltersName } from './SearchSiretFiltersName';
import {
    SearchSiretFiltersNameFromJSON,
    SearchSiretFiltersNameFromJSONTyped,
    SearchSiretFiltersNameToJSON,
    SearchSiretFiltersNameToJSONTyped,
} from './SearchSiretFiltersName';
import type { SearchSiretFiltersFacilityType } from './SearchSiretFiltersFacilityType';
import {
    SearchSiretFiltersFacilityTypeFromJSON,
    SearchSiretFiltersFacilityTypeFromJSONTyped,
    SearchSiretFiltersFacilityTypeToJSON,
    SearchSiretFiltersFacilityTypeToJSONTyped,
} from './SearchSiretFiltersFacilityType';
import type { SearchSiretFiltersPostalCode } from './SearchSiretFiltersPostalCode';
import {
    SearchSiretFiltersPostalCodeFromJSON,
    SearchSiretFiltersPostalCodeFromJSONTyped,
    SearchSiretFiltersPostalCodeToJSON,
    SearchSiretFiltersPostalCodeToJSONTyped,
} from './SearchSiretFiltersPostalCode';
import type { SearchSirenFiltersSiren } from './SearchSirenFiltersSiren';
import {
    SearchSirenFiltersSirenFromJSON,
    SearchSirenFiltersSirenFromJSONTyped,
    SearchSirenFiltersSirenToJSON,
    SearchSirenFiltersSirenToJSONTyped,
} from './SearchSirenFiltersSiren';
import type { SearchSiretFiltersCountrySubdivision } from './SearchSiretFiltersCountrySubdivision';
import {
    SearchSiretFiltersCountrySubdivisionFromJSON,
    SearchSiretFiltersCountrySubdivisionFromJSONTyped,
    SearchSiretFiltersCountrySubdivisionToJSON,
    SearchSiretFiltersCountrySubdivisionToJSONTyped,
} from './SearchSiretFiltersCountrySubdivision';
import type { SearchSiretFiltersSiret } from './SearchSiretFiltersSiret';
import {
    SearchSiretFiltersSiretFromJSON,
    SearchSiretFiltersSiretFromJSONTyped,
    SearchSiretFiltersSiretToJSON,
    SearchSiretFiltersSiretToJSONTyped,
} from './SearchSiretFiltersSiret';

/**
 * 
 * @export
 * @interface SearchSiretFilters
 */
export interface SearchSiretFilters {
    /**
     * 
     * @type {SearchSiretFiltersSiret}
     * @memberof SearchSiretFilters
     */
    siret?: SearchSiretFiltersSiret;
    /**
     * 
     * @type {SearchSirenFiltersSiren}
     * @memberof SearchSiretFilters
     */
    siren?: SearchSirenFiltersSiren;
    /**
     * 
     * @type {SearchSiretFiltersFacilityType}
     * @memberof SearchSiretFilters
     */
    facilityType?: SearchSiretFiltersFacilityType;
    /**
     * 
     * @type {SearchSiretFiltersName}
     * @memberof SearchSiretFilters
     */
    name?: SearchSiretFiltersName;
    /**
     * 
     * @type {SearchSiretFiltersAddressLines}
     * @memberof SearchSiretFilters
     */
    addressLines?: SearchSiretFiltersAddressLines;
    /**
     * 
     * @type {SearchSiretFiltersPostalCode}
     * @memberof SearchSiretFilters
     */
    postalCode?: SearchSiretFiltersPostalCode;
    /**
     * 
     * @type {SearchSiretFiltersCountrySubdivision}
     * @memberof SearchSiretFilters
     */
    countrySubdivision?: SearchSiretFiltersCountrySubdivision;
    /**
     * 
     * @type {SearchSiretFiltersLocality}
     * @memberof SearchSiretFilters
     */
    locality?: SearchSiretFiltersLocality;
    /**
     * 
     * @type {SearchSiretFiltersAdministrativeStatus}
     * @memberof SearchSiretFilters
     */
    administrativeStatus?: SearchSiretFiltersAdministrativeStatus;
}

/**
 * Check if a given object implements the SearchSiretFilters interface.
 */
export function instanceOfSearchSiretFilters(value: object): value is SearchSiretFilters {
    return true;
}

export function SearchSiretFiltersFromJSON(json: any): SearchSiretFilters {
    return SearchSiretFiltersFromJSONTyped(json, false);
}

export function SearchSiretFiltersFromJSONTyped(json: any, ignoreDiscriminator: boolean): SearchSiretFilters {
    if (json == null) {
        return json;
    }
    return {
        
        'siret': json['siret'] == null ? undefined : SearchSiretFiltersSiretFromJSON(json['siret']),
        'siren': json['siren'] == null ? undefined : SearchSirenFiltersSirenFromJSON(json['siren']),
        'facilityType': json['facilityType'] == null ? undefined : SearchSiretFiltersFacilityTypeFromJSON(json['facilityType']),
        'name': json['name'] == null ? undefined : SearchSiretFiltersNameFromJSON(json['name']),
        'addressLines': json['addressLines'] == null ? undefined : SearchSiretFiltersAddressLinesFromJSON(json['addressLines']),
        'postalCode': json['postalCode'] == null ? undefined : SearchSiretFiltersPostalCodeFromJSON(json['postalCode']),
        'countrySubdivision': json['countrySubdivision'] == null ? undefined : SearchSiretFiltersCountrySubdivisionFromJSON(json['countrySubdivision']),
        'locality': json['locality'] == null ? undefined : SearchSiretFiltersLocalityFromJSON(json['locality']),
        'administrativeStatus': json['administrativeStatus'] == null ? undefined : SearchSiretFiltersAdministrativeStatusFromJSON(json['administrativeStatus']),
    };
}

export function SearchSiretFiltersToJSON(json: any): SearchSiretFilters {
    return SearchSiretFiltersToJSONTyped(json, false);
}

export function SearchSiretFiltersToJSONTyped(value?: SearchSiretFilters | null, ignoreDiscriminator: boolean = false): any {
    if (value == null) {
        return value;
    }

    return {
        
        'siret': SearchSiretFiltersSiretToJSON(value['siret']),
        'siren': SearchSirenFiltersSirenToJSON(value['siren']),
        'facilityType': SearchSiretFiltersFacilityTypeToJSON(value['facilityType']),
        'name': SearchSiretFiltersNameToJSON(value['name']),
        'addressLines': SearchSiretFiltersAddressLinesToJSON(value['addressLines']),
        'postalCode': SearchSiretFiltersPostalCodeToJSON(value['postalCode']),
        'countrySubdivision': SearchSiretFiltersCountrySubdivisionToJSON(value['countrySubdivision']),
        'locality': SearchSiretFiltersLocalityToJSON(value['locality']),
        'administrativeStatus': SearchSiretFiltersAdministrativeStatusToJSON(value['administrativeStatus']),
    };
}

