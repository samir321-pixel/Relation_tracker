"""
Construct and manage DataFrame objects from various file types.

This module provides functionality to create pandas DataFrame objects
from files stored in external storage systems. Supported file types
include CSV, Excel, TSV, and TXT, with specific parsing logic tailored
to each format. Retrieval of files is facilitated through a storage
service integration, and data is managed using pandas.
"""
import io
from os import PathLike
from typing import Optional

import pandas as pd
from common.enums import StorageObjectExtensionEnum
from common.service import StorageService


class DataFrameBuilder:
    """
    Construct and manage DataFrame objects from various file types.

    This class provides methods to create pandas DataFrame objects from files stored in external storage systems.
    It supports multiple file formats including CSV, Excel, TSV, and TXT. The specific implementation ensures seamless
    handling of different file extensions with appropriate parsing logic. This class relies on a storage service for
    retrieving file objects and pandas for DataFrame manipulations.
    """

    def build_dataframe(self, rows: int = None) -> Optional[pd.DataFrame]:
        """
        Build a dataframe from a stored file.

        This method reads a file from a storage service and builds a Pandas DataFrame
        based on the file's content and type. The file's type is determined by its
        extension, and the appropriate processing method is selected accordingly.

        Parameters:
        rows: int, optional
            The number of rows to read from the file. If None, the entire file is read.

        Returns:
        Optional[pandas.DataFrame]
            A Pandas DataFrame constructed from the file's content. Returns None if
            the file could not be retrieved or processed.
        """
        file = StorageService.get_object(bucket_name=self.bucket, key=self.full_path)
        if file:
            file_content = io.BytesIO(file["Body"].read())
            file_extension = self.extension
            if file_extension == StorageObjectExtensionEnum.CSV.value:
                return self._build_csv_dataframe(file_content, rows)
            elif file_extension == StorageObjectExtensionEnum.EXCEL.value:
                return self._build_excel_dataframe(file_content, rows)
            elif file_extension == StorageObjectExtensionEnum.TSV.value:
                return self._build_tsv_dataframe(file_content, rows)
            elif file_extension == StorageObjectExtensionEnum.TXT.value:
                return self._build_txt_dataframe(file_content, rows)

    def _build_csv_dataframe(
        self, file_content: str | PathLike[str], rows: int = None
    ) -> Optional[pd.DataFrame]:
        """
        Build a CSV dataframe from a given file content.

        This function reads a CSV file and converts its content into a
        pandas DataFrame. The number of rows to read can be optionally
        specified if fewer rows are required.

        Args:
        file_content: File content to read, provided as a string path or a PathLike object.
        rows: Number of rows to read from the file. Defaults to None, meaning all rows
              will be read.

        Returns:
        Optional[pd.DataFrame]: A DataFrame containing the parsed CSV content. Returns
                                 None if the file is empty or cannot be read.
        """
        return pd.read_csv(file_content, nrows=rows, dtype=str)

    def _build_excel_dataframe(
        self, file_content: str | PathLike[str], rows: int = None
    ) -> Optional[pd.DataFrame]:
        """
        Create a DataFrame from an Excel file.

        This method reads the provided Excel file content and returns a pandas
        DataFrame. The number of rows to be read can be specified using the
        `rows` parameter. It utilizes the `openpyxl` engine to handle
        Excel files.

        Parameters:
        file_content: str | PathLike[str]
            The path to the Excel file or a string containing the file content.

        rows: int, optional
            The number of rows to read from the Excel file. If not specified,
            all rows will be read.

        Returns:
        Optional[pandas.DataFrame]
            A DataFrame containing the data from the Excel file. If the file
            content is invalid or other issues occur during reading, None
            will be returned.
        """
        return pd.read_excel(file_content, nrows=rows, dtype=str, engine="openpyxl")

    def _build_tsv_dataframe(
        self, file_content: str | PathLike[str], rows: int = None
    ) -> Optional[pd.DataFrame]:
        """
        Build a DataFrame from a TSV file.

        Reads a tab-separated values (TSV) file and creates a pandas
        DataFrame. Supports loading a specified number of rows and
        ensures all data is read as strings.

        Parameters:
            file_content: str | PathLike[str]
                The file path or file-like object containing the TSV data.
            rows: int, optional
                The number of rows to read from the start of the file. If
                None, all rows are read.

        Returns:
            Optional[pd.DataFrame]:
                A pandas DataFrame containing the TSV data, or None if
                the file could not be read.
        """
        return pd.read_csv(file_content, nrows=rows, dtype=str, sep="\t")

    def _build_txt_dataframe(
        self, file_content: str | PathLike[str], rows: int = None
    ) -> Optional[pd.DataFrame]:
        """
        Create a DataFrame from tab-separated text file content.

        This method reads the provided tab-separated text file content
        and attempts to construct a pandas DataFrame. If the resulting
        DataFrame has only one column, it retries without specifying a
        separator.

        Args:
            file_content: A file-like object or a string representing the path to the
                tab-separated text file to read.
            rows: The optional number of rows to read from the file. If not specified,
                all rows will be read.

        Returns:
            A pandas DataFrame constructed from the file content, or None if the input
            file content is invalid or cannot be processed.
        """
        df = pd.read_csv(file_content, nrows=rows, sep="\t", dtype=str)
        if df.shape[1] > 1:
            return df
        file_content.seek(0)
        return pd.read_csv(file_content, nrows=rows, dtype=str)
